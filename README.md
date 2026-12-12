# Hugging Face AI Agents Course

My work through the free [Hugging Face AI Agents Course](https://huggingface.co/learn/agents-course/en/unit0/introduction) — beginner to expert in understanding, using and building AI agents.

Account: Brucedeb88 (Hugging Face)

## Unit 1 — Introduction to Agents (complete)

See [unit1-study-notes.md](unit1-study-notes.md) for the full notes in simple
Roman Bengali + English terms.

One-line takeaway: **Agent = LLM (brain) + Tools (body) + Think → Act → Observe loop.**
The LLM thinks, acts through tools, observes the result, and thinks again until
the goal is complete.

Topics covered:

- What an Agent is — reasoning + planning + action through tools
- LLM as the brain — next-token prediction, Transformer, autoregressive
- Messages and special tokens — system / user / assistant roles, EOS, chat templates
- Tools — description, inputs, outputs; read-only vs action tools
- Think → Act → Observe cycle
- Chain-of-Thought vs ReAct
- Actions and observations — feedback, reflection, adapting the plan
- smolagents and the first agent, Alfred

Certificate: passing the Unit 1 quiz earns the Certificate of Fundamentals of
Agents. The quiz is for the student to take in their own account — it is not
done here.

## Alfred — the first agent

In [unit1-alfred/](unit1-alfred/): Alfred the butler plans a party at Wayne
Manor, with 3 tools — `suggest_menu`, `party_ready_time`, `count_guests`.

### Run locally (no key needed)

```bash
cd unit1-alfred
python3 -m venv .venv && .venv/bin/pip install -q smolagents pytest
.venv/bin/python alfred.py "Prepare a formal menu for the party. Tasks take 30 + 60 + 45 + 45 minutes."
.venv/bin/python -m pytest test_alfred.py -q
```

The local run shows the Think → Act → Observe loop and calls the real tools.
Tests: 5/5 pass.

Example local output: formal menu — "3-course dinner with wine and dessert",
180 minutes of preparation, ready time calculated from now.

### Run with the real smolagents agent (needs a Hugging Face token)

```bash
HF_TOKEN=hf_... .venv/bin/python alfred.py --smolagents "Prepare a formal menu for the party."
```

Status on 2026-12-12: the real smolagents run did **not** succeed with the
stored token `alfred-unit1`. That token is fine-grained **read-only** and
Hugging Face returned:

> 403 Forbidden: This authentication method does not have sufficient
> permissions to call Inference Providers on behalf of user Brucedeb88.

Update later the same day: a Full Access token `alfred-full` was created and
saved to the local Hugging Face Hub login (verified with `whoami` as
Brucedeb88). Auth now passes, but Inference Providers returns **402 Payment
Required** — "Purchase pre-paid credits to continue using Inference Providers.
Alternatively, subscribe to PRO to get monthly included credits." The default
model also returned "not supported by any provider you have enabled", and
`Qwen/Qwen2.5-72B-Instruct` returned the 402. So the real smolagents agent
needs paid Inference credits or a PRO subscription, not just a token with
the right permission. Full details are in
[unit1-study-notes.md](unit1-study-notes.md).

## Repo layout

- `README.md` — this file
- `unit1-study-notes.md` — Unit 1 complete study notes + practice questions
- `unit1-alfred/alfred.py` — tools + local loop + real smolagents `CodeAgent` path
- `unit1-alfred/test_alfred.py` — 5 tests
- `unit1-alfred/README.md` — Alfred run instructions
