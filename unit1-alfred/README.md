# Unit 1 — Alfred, the first agent

Hugging Face AI Agents Course, Unit 1: Introduction to Agents.

## Run (no key needed)

```bash
python3 -m venv .venv && .venv/bin/pip install -q smolagents pytest
.venv/bin/python alfred.py "Prepare a formal menu for the party. Tasks take 30 + 60 + 45 + 45 minutes."
.venv/bin/python -m pytest test_alfred.py -q
```

The local run shows the Think → Act → Observe loop and calls the real tools.

## Run with the real smolagents agent (needs a Hugging Face token)

```bash
HF_TOKEN=hf_... .venv/bin/python alfred.py --smolagents "Prepare a formal menu for the party."
```

## Tools (3)

| Tool | Ki kore |
| --- | --- |
| `suggest_menu(occasion)` | casual / formal / superhero occasion-er jonno menu suggest kore |
| `party_ready_time(minutes)` | ekhon theke kotokhon-e party ready hobe, time dey |
| `count_guests(guest_list)` | comma diye dewa guest list count kore |

## Files

- `alfred.py` — tools + local Think-Act-Observe loop + real smolagents `CodeAgent` path
- `test_alfred.py` — 5 tests
