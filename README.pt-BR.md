# Synthetic Media Detector Guide · ara2066

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> Verifique a impressão digital antes de compartilhar o clipe.

Guia de verificação de deepfakes e mídia sintética: pontue proveniência, metadados, consistência e corroboração antes de confiar numa mídia.

## O que faz

A local-first Python agent (standard library only, zero dependencies) with a dark premium dashboard — media fingerprint check, accent `#fb923c` — in English, Portuguese and Spanish. It scores six dimensions (0–5, weighted; the risk dimension is inverted) into a 0–100 index with a band, strongest drivers and next actions:

- **Credenciais de proveniência** (2/5 in the demo)
- **Rastreabilidade da fonte** (3/5 in the demo)
- **Consistência audiovisual** (4/5 in the demo)
- **Coerência dos metadados** (3/5 in the demo)
- **Corroboração independente** (4/5 in the demo)
- **Sinais de manipulação** (2/5 in the demo, risco)

## Demo determinística

```text
ara2066 Synthetic Media Detector Guide — demo (fictional, 2026-12-18)
- Provenance credentials: 2/5
- Source traceability: 3/5
- Audio-visual consistency: 4/5
- Metadata coherence: 3/5
- Independent corroboration: 4/5
- Manipulation signs: 2/5 (risk)
Index: 62.5/100 — Uncertain — verify more
Next actions:
- Strengthen provenance credentials before relying on this scenario.
- Strengthen source traceability before relying on this scenario.
- Strengthen metadata coherence before relying on this scenario.
Note: A checklist, not a forensic detector. No score here proves a file is real or fake; seek provenance credentials and independent corroboration.
```

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Como rodar

```sh
./bin/ara2066 demo
./bin/ara2066 assess exemplo/cenario.json
./bin/ara2066 grafico assets/grafico.svg   # TypeScript agents print the SVG to stdout
./bin/ara2066 serve   # http://127.0.0.1:20660
./bin/ara2066 --version
make check
```

## API

- `GET /api/health` → `{"ok":true,"agente":"ara2066","porta":20660}`
- `GET /api/demo` → deterministic demo result as JSON
- `POST /api/assess` with `{"values":{...0-5 per dimension...}}` → score, band, drivers, recommendation codes

## Testes

`make check` runs the test suite (including trilingual UI/README checks), verifies `assets/grafico.svg` byte-for-byte against the `grafico` command, and runs the demo and the example assessment.

## Privacidade

Binds only to `127.0.0.1:20660`. No external network, no CDN, no telemetry, no accounts. Your inputs never leave this machine.

## Limites honestos

É uma lista de verificação, não um detector forense. Nenhuma pontuação prova que um arquivo é real ou falso; busque credenciais de proveniência e corroboração independente. The index is a transparent weighted average of your own 0–5 judgements — garbage in, garbage out. Demo data is fictional and fixed (2026-12-18).

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
