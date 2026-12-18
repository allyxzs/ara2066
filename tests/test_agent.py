import json,os,sys,threading,unittest,urllib.request
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from ara2066_pkg.core import DIMS,PORT,assess,demo,demo_text,grafico
from ara2066_pkg.web import PAGE
from ara2066_pkg.server import make_server
ROOT=os.path.join(os.path.dirname(__file__),"..")
class T(unittest.TestCase):
    def test_port(self): self.assertEqual(PORT,20660)
    def test_demo_score(self): self.assertEqual(demo()["score"],62.5)
    def test_demo_band(self): self.assertEqual(demo()["band"],"mid")
    def test_clamp(self): self.assertLessEqual(assess({d["key"]:99 for d in DIMS})["score"],100)
    def test_risk_inversion(self):
        hi=assess({d["key"]:5 for d in DIMS})["score"]; lo=assess({d["key"]:(0 if d["risk"] else 5) for d in DIMS})["score"]; self.assertGreater(lo,hi)
    def test_drivers_recs(self): r=demo(); self.assertEqual((len(r["drivers"]),len(r["recommendations"])),(3,3))
    def test_demo_text(self): self.assertIn("fictional",demo_text())
    def test_grafico(self): self.assertEqual(grafico(),grafico()); self.assertIn("#fb923c",grafico())
    def test_i18n_keys(self):
        for k in ["subtitle", "slogan", "inputs", "demo", "assess", "result", "score", "drivers", "actions", "note", "footer", "ready", "error", "risk", "title", "dim_provenance", "rec_provenance", "dim_source_trace", "rec_source_trace", "dim_av_consistency", "rec_av_consistency", "dim_metadata", "rec_metadata", "dim_corroboration", "rec_corroboration", "dim_manipulation_signs", "rec_manipulation_signs", "rec_maintain", "band_low", "band_mid", "band_high"]: self.assertEqual(PAGE.count('"'+k+'":'),3,k)
    def test_selector_storage_default(self):
        for s in ('data-lang="en"','data-lang="pt"','data-lang="es"',"localStorage",'||"en"'): self.assertIn(s,PAGE)
    def test_readmes(self):
        for f in ("README.md","README.pt-BR.md","README.es.md"):
            s=open(os.path.join(ROOT,f),encoding="utf-8").read(); self.assertIn("README.pt-BR.md",s); self.assertIn("README.es.md",s)
    def test_server(self):
        srv=make_server(0); port=srv.server_address[1]; th=threading.Thread(target=srv.serve_forever,daemon=True); th.start()
        try:
            h=json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health")); self.assertEqual(h,{"ok":True,"agente":"ara2066","porta":20660})
            d=json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo")); self.assertEqual(d["score"],62.5)
            req=urllib.request.Request(f"http://127.0.0.1:{port}/api/assess",data=json.dumps({"values":d["values"]}).encode(),headers={"Content-Type":"application/json"})
            self.assertEqual(json.load(urllib.request.urlopen(req))["score"],d["score"])
            self.assertIn("Synthetic Media Detector Guide",urllib.request.urlopen(f"http://127.0.0.1:{port}/").read().decode())
        finally: srv.shutdown()
if __name__=="__main__": unittest.main()
