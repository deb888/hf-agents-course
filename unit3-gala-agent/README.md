# Gala Agent — Unit 3 Agentic RAG

Hugging Face AI Agents Course, Unit 3 use case: **Agentic RAG**.
Alfred hosts the gala and answers guest questions with real retrieved data.

## Ki ache

- `retriever.py` — guest RAG tool. Real dataset `agents-course/unit3-invitees`
  (3 jon guest: Ada Lovelace, Dr. Nikola Tesla, Marie Curie — kono invented
  guest nei), BM25 keyword search, top-3 result. Kono embedding / paid
  inference lage na.
- `tools.py` — `weather_info` (dummy weather, course-er design — real forecast
  na), `hub_stats` (Hub-e author-er sobcheye downloaded model, real data),
  `web_search` (DuckDuckGo).
- `app.py` — 4-ta tool miliye Alfred agent. Local loop + asol smolagents
  CodeAgent + Gradio chat UI.
- `test_gala_agent.py` — pytest tests, local-e chole, kono key lage na.

## Local-e chalao (key lage na)

```bash
cd unit3-gala-agent
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python app.py "Tell me about Lady Ada Lovelace"
.venv/bin/python app.py "What's the weather like in Paris tonight? Fireworks?"
.venv/bin/python app.py "What is the most popular model by Qwen?"
.venv/bin/python -m pytest test_gala_agent.py -q
```

Chat UI (browser-e khulbe, key lage na):

```bash
.venv/bin/python app.py --ui
```

> Note: ei sandbox-e Gradio chalate `NO_PROXY=localhost,127.0.0.1`
> dite hoy (proxy env var-er httpx issue); HF Space-e eta lagbe na.

## Asol smolagents agent (paid credits / PRO lagbe)

```bash
HF_TOKEN=hf_... .venv/bin/python app.py --smolagents "Tell me about Lady Ada Lovelace"
```

> Honest note (2026-12-13): amader `alfred-full` token diye test kora —
> auth pass kore, kintu Inference Providers **402 Payment Required** dey.
> Tai asol model chalate pre-paid credits ba PRO lagbe. Local loop ar
> Gradio UI free-te chole.

## Space hishebe deploy

Space: `Brucedeb88/Unit3_Gala_Agent` — Gradio SDK, `app.py` entry point.
HF_TOKEN secret hishebe dite hobe (Space settings → Variables and secrets),
kintu free account-e live model-er jonnoo 402 asbe — PRO/credits chara
Space-eo asol model cholbe na. Local mode-e Space-er UI cholbe na, karon
Space-er app.py GradioUI + real model use kore; tai Space deploy korar
age ei limitation-ta mone rakho.

## Course source

- Unit 3 pages: `course-content/unit3/agentic-rag/` (invitees, tools, agent)
- Template Space: `agents-course/Unit_3_Agentic_RAG` (Apache-2.0) —
  ekhaner code amar nijer lekha, course-er idea follow kore; template
  theke verbatim copy kora hoyni.
