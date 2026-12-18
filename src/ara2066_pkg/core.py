AGENT="ara2066"; PORT=20660; NAME="Synthetic Media Detector Guide"
DIMS=[{'key': 'provenance', 'label': 'Provenance credentials', 'weight': 3, 'risk': False, 'demo': 2}, {'key': 'source_trace', 'label': 'Source traceability', 'weight': 3, 'risk': False, 'demo': 3}, {'key': 'av_consistency', 'label': 'Audio-visual consistency', 'weight': 2, 'risk': False, 'demo': 4}, {'key': 'metadata', 'label': 'Metadata coherence', 'weight': 2, 'risk': False, 'demo': 3}, {'key': 'corroboration', 'label': 'Independent corroboration', 'weight': 3, 'risk': False, 'demo': 4}, {'key': 'manipulation_signs', 'label': 'Manipulation signs', 'weight': 3, 'risk': True, 'demo': 2}]
NOTE="A checklist, not a forensic detector. No score here proves a file is real or fake; seek provenance credentials and independent corroboration."
BANDS=["Strong synthetic-media warning signs", "Uncertain — verify more", "Consistent with authentic media"]
def assess(values):
    values=values or {}; vals={}; num=0; den=0
    for d in DIMS:
        try: v=float(values.get(d["key"],d["demo"]))
        except (TypeError,ValueError): v=float(d["demo"])
        v=max(0.0,min(5.0,v)); vals[d["key"]]=int(v) if v==int(v) else v
        num+=d["weight"]*((5-v) if d["risk"] else v); den+=d["weight"]
    score=round(100*num/(5*den),1); band="low" if score<40 else "mid" if score<70 else "high"
    eff=lambda d:(5-vals[d["key"]]) if d["risk"] else vals[d["key"]]
    drivers=[d["key"] for d in sorted(DIMS,key=lambda d:-d["weight"]*eff(d))[:3]]
    recommendations=[d["key"] for d in sorted(DIMS,key=eff)[:3]]
    return {"agent":AGENT,"values":vals,"score":score,"band":band,"bandLabel":BANDS[["low","mid","high"].index(band)],"drivers":drivers,"recommendations":recommendations,"note":NOTE}
def demo(): return assess({d["key"]:d["demo"] for d in DIMS})
def demo_text():
    r=demo(); lines=[f"{AGENT} {NAME} — demo (fictional, 2026-12-18)"]
    for d in DIMS: lines.append(f"- {d['label']}: {d['demo']}/5"+(" (risk)" if d["risk"] else ""))
    lines.append(f"Index: {r['score']:.1f}/100 — {r['bandLabel']}"); lines.append("Next actions:")
    for k in r["recommendations"]:
        d=next(x for x in DIMS if x["key"]==k)
        lines.append("- "+(f"Reduce {d['label'].lower()} with explicit safeguards and review." if d["risk"] else f"Strengthen {d['label'].lower()} before relying on this scenario."))
    lines.append("Note: "+NOTE); return "\n".join(lines)
def grafico():
    r=demo(); rows=""; y=70
    for d in DIMS:
        eff=(5-d["demo"]) if d["risk"] else d["demo"]
        rows+=f'<text x="30" y="{y+16}" fill="#eef2ff" font-size="15">{d["label"]}</text><rect x="330" y="{y}" width="450" height="22" rx="11" fill="#1e293b"/><rect x="330" y="{y}" width="{eff*90}" height="22" rx="11" fill="#fb923c"/><text x="795" y="{y+16}" fill="#eef2ff" font-size="15">{d["demo"]}/5</text>\n'; y+=42
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 360" font-family="system-ui,sans-serif"><rect width="860" height="360" rx="24" fill="#070b14"/><text x="30" y="42" fill="#fb923c" font-size="24" font-weight="bold">{NAME} — demo index {r["score"]:.1f}</text>\n{rows}</svg>\n'
