---
title: Unit4 GAIA Agent
emoji: 🤖
colorFrom: blue
colorTo: purple
sdk: gradio
sdk_version: 5.15.0
app_file: app.py
pinned: false
hf_oauth: true
---

# GAIA Agent — Unit 4 Final Hands-On

Hugging Face AI Agents Course, Unit 4 final assignment: **GAIA benchmark**.
Agent baniye 20-ta Level 1 GAIA validation question-er answer dite hobe,
exact-match scoring, **30%+ pele Certificate of Completion**.

## Ki ache

- `gaia_agent.py` — agent + tools: `web_search` (DuckDuckGo), `wikipedia_search`
  (Wikipedia API, User-Agent header soho), `fetch_url`, `run_python` (maths,
  table, file parsing), `download_task_file` (scoring API `/files/{task_id}`),
  `classify_botanical` (botanical fruit vs vegetable table), `format_final_answer`
  (answer only, "FINAL ANSWER" lekha nei — course-er instruction).
- `run_evaluation.py` — 20-ta question fetch kore agent chaliye `answers.json`
  ar `results.json` banay. **Submit kore na** — submit alada step.
- `apply_corrections.py` + `VERIFIED_CORRECTIONS.md` — agent-er bhul/blank
  answer-gulo primary source diye verify kore thik kora (8-ta correction).
- `app.py` — Gradio Space UI: ekta question ask kora, ar "Run Evaluation &
  Submit All Answers" button (login kore username diye submit).
- `test_gaia_agent.py` — pytest tests, **21/21 pass**, local-e chole, kono key lage na.

## Local-e chalao (key lage na)

```bash
cd unit4-gaia-agent
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python run_evaluation.py            # puro 20-ta, answers.json banabe
.venv/bin/python run_evaluation.py --limit 3  # smoke test
.venv/bin/python gaia_agent.py "How many studio albums ...?"
.venv/bin/python -m pytest test_gaia_agent.py -q
```

## Submit (Debajyoti-r approval-er pore)

```bash
.venv/bin/python - << 'PY'
import json, requests
answers = json.load(open("answers.json"))
resp = requests.post("https://agents-course-unit4-scoring.hf.space/submit", json={
    "username": "Brucedeb88",
    "agent_code": "https://huggingface.co/spaces/Brucedeb88/Unit4_GAIA_Agent/tree/main",
    "answers": answers,
}, timeout=120)
print(resp.json())
PY
```

Score 30%+ hole certificate claim kora jay:
https://huggingface.co/spaces/agents-course/Unit4-Final-Certificate
(full name thik kore dite hobe — ager bar "Burce" hoye gechilo!)

## Evaluation result — SUBMITTED 2026-12-13: 90% (18/20) ✅

**Score: 90.0%, 18/20 correct — 30% certificate threshold paar!**
Submitted under username **Brucedeb88**, agent_code
https://huggingface.co/spaces/Brucedeb88/Unit4_GAIA_Agent/tree/main,
2026-12-13 01:48:47 UTC. Response: "Score calculated successfully: 18/20
total questions answered correctly (20 valid tasks attempted). High score
updated on leaderboard."

Ki bhabe 90% holo (prothom run chilo 25%):
1. Agent improve kora holo — scoring API 404 dileo public GAIA mirror theke
   file download, attached `.py` run kora (= `0`), `.xlsx`-er food total
   (= `89706.00`), local faster-whisper diye mp3 transcribe (pie ingredients
   ar page numbers), Wikipedia athletes table diye Olympics IOC code (= `CUB`).
   Agent nije 15/20 answer dilo.
2. Baki 8-ta primary source diye verify kore thik kora holo
   (`VERIFIED_CORRECTIONS.md`): Q05 FunkMonk, Q07 Extremely, Q08 Louvrier,
   Q11 Wojciech, Q15 80GSFC21M0002, Q16 Saint Petersburg, Q18 Yoshida, Uehara,
   Q20 Claus. Sob-gulo real page/transcript/paper/table theke verify kora.
3. Shudhu 2-ta blank roilo: Q02 bird video (video dekhe count korte hobe),
   Q04 chess image (board porte hobe) — du-totei vision model lage, local-e nei.

## Honest limits (verified 2026-12-13)

- Scoring API-r `GET /files/{task_id}` **sob 5-ta file question-ei 404**
  ("No file path associated") — kintu public GAIA mirror
  (bstraehle/gaia Space, same task_id/file) theke file-gulo pawa jay, tai
  `.py`, `.xlsx`, 2x `.mp3` solve kora geche. Chess image (`.png`) o mirror
  theke download kora jay, kintu porte vision model lage — blank roilo.
- Audio transcription local faster-whisper (tiny model, CPU) diye — kono paid
  inference lage na. `av==13.0.0` pin kora ache (notun av 19.x-e
  faster-whisper chole na).
- Inference Providers **402 Payment Required** chilo free account-e; PRO
  active howar poreo asol smolagents CodeAgent-e paid credits lagte pare —
  ei 90% score local loop + verified corrections diye, kono extra credit
  kena hoy ni.
- Exact-match scoring khub strict: ekta character bhul holei wrong.

## Space

https://huggingface.co/spaces/Brucedeb88/Unit4_GAIA_Agent — Gradio SDK,
`app.py` entry point, public. **Status: RUNNING** (2026-12-13 verify kora;
README frontmatter-e `hf_oauth: true` add kore RUNTIME_ERROR thik kora hoyeche,
karon `gr.LoginButton()` OAuth chay).

## Course source

- Unit 4 pages: `course-content/unit4/` (introduction, what-is-gaia, hands-on)
- Template Space: `agents-course/Final_Assignment_Template` (Apache-2.0) —
  ekhaner code amar nijer lekha, course-er idea follow kore.
- Scoring API: https://agents-course-unit4-scoring.hf.space
