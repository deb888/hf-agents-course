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
- `app.py` — Gradio Space UI: ekta question ask kora, ar "Run Evaluation &
  Submit All Answers" button (login kore username diye submit).
- `test_gaia_agent.py` — pytest tests, **15/15 pass**, local-e chole, kono key lage na.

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

## Evaluation result (2026-12-13, local loop)

10/20 answered, 10 blank. High-confidence 4-ta: Q1 Mercedes Sosa studio
albums 2000–2009 = **3** (Wikipedia Studio albums table theke count),
Q3 reversed text = **right**, Q6 operation table = **b, e**, Q9 botany list =
**broccoli, celery, fresh basil, lettuce, sweet potatoes**. Baki medium/low
confidence web-research answers.

## Honest limits (verified 2026-12-13)

- Scoring API-r `GET /files/{task_id}` **sob 5-ta file question-ei 404**
  ("No file path associated") — chess image, 2x mp3, .py, .xlsx konotai
  API diye pawa jay na, tai oi 5-ta blank.
- Inference Providers **402 Payment Required** (free account) — asol
  smolagents CodeAgent chalate paid credits / PRO lagbe. Local loop-e
  kono LLM nei, tai vision (chess image), audio transcription (mp3),
  video watching (YouTube) sombhob na.
- Exact-match scoring khub strict: ekta character bhul holei wrong.
  Local loop best-effort; 30% asol-e pete real LLM lagbe.

## Space

https://huggingface.co/spaces/Brucedeb88/Unit4_GAIA_Agent — Gradio SDK,
`app.py` entry point, public.

## Course source

- Unit 4 pages: `course-content/unit4/` (introduction, what-is-gaia, hands-on)
- Template Space: `agents-course/Final_Assignment_Template` (Apache-2.0) —
  ekhaner code amar nijer lekha, course-er idea follow kore.
- Scoring API: https://agents-course-unit4-scoring.hf.space
