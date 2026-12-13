"""Gala Agent — Unit 3 Agentic RAG (Hugging Face AI Agents Course).

Alfred hosts the gala. He has 4 tools:
  guest_info_retriever (RAG over the real invitees dataset),
  weather_info (dummy weather, for the fireworks),
  hub_stats (most-downloaded Hub model by an author),
  web_search (DuckDuckGo).

Three ways to run:
  1. No key needed (default):
       python app.py "Tell me about Lady Ada Lovelace"
     Deterministic local Think -> Act -> Observe loop, calling the real tools.
  2. Chat UI, no key needed:
       python app.py --ui
     Opens a Gradio chat window running the same local loop.
  3. Real smolagents agent (needs paid Inference credits / PRO):
       HF_TOKEN=... python app.py --smolagents "Tell me about Lady Ada Lovelace"
     Uses CodeAgent + InferenceClientModel, exactly like the course.
     NOTE (2026-12-13): Inference Providers currently returns
     402 Payment Required on a free account, so this path needs
     pre-paid credits or a PRO subscription. The local loop above
     is the way to run it for free.
"""
import os
import re
import sys

try:
    from smolagents import CodeAgent, InferenceClientModel
except ImportError:  # pragma: no cover - venv has smolagents installed
    CodeAgent = InferenceClientModel = None

from retriever import guest_info_retriever, load_guests, search_guests
from tools import hub_stats, weather_info, web_search

TOOLS = [guest_info_retriever, weather_info, hub_stats, web_search]

# Guest names from the real dataset, for the local loop's routing.
KNOWN_GUESTS = ["ada lovelace", "nikola tesla", "marie curie"]


def _find_guest_name(task: str):
    low = task.lower()
    for name in KNOWN_GUESTS:
        if name in low or name.split()[-1] in low:
            return name
    return None


def run_local(task: str) -> str:
    """Deterministic Think-Act-Observe loop (no LLM / no key needed)."""
    print(f"Task: {task}\n")
    parts = []

    guest_name = _find_guest_name(task)
    if guest_name:
        print("Thought: This is about a gala guest — I need the guest retriever.")
        print(f"Action: guest_info_retriever(query='{task}')")
        info = guest_info_retriever(task)
        print(f"Observation: {info}\n")
        parts.append(info)

    if "weather" in task.lower() or "firework" in task.lower():
        place = "Paris"
        m = re.search(r"in ([A-Z][a-z]+)", task)
        if m:
            place = m.group(1)
        print("Thought: Fireworks need the weather — check it before deciding.")
        print(f"Action: weather_info(location='{place}')")
        w = weather_info(place)
        print(f"Observation: {w}\n")
        parts.append(w)
        if "Clear" in w:
            parts.append("Clear skies — perfect for the fireworks display tonight.")
        else:
            parts.append("Weather may not be ideal for fireworks — keep an eye on it.")

    m = re.search(r"(?:by|from|of)\s+([A-Za-z0-9_.-]+)", task)
    if ("model" in task.lower() or "hub" in task.lower()) and m:
        author = m.group(1).strip(".,?")
        print("Thought: They want Hub stats — fetch the author's top model.")
        print(f"Action: hub_stats(author='{author}')")
        h = hub_stats(author)
        print(f"Observation: {h}\n")
        parts.append(h)

    if "search" in task.lower() or "latest" in task.lower() or "recent" in task.lower():
        print("Thought: This needs up-to-date info — search the web.")
        print(f"Action: web_search(query='{task}')")
        s = web_search(task)
        print(f"Observation: {s[:500]}\n")
        parts.append(s[:1000])

    if not parts:
        # No tool matched: still answer from the guest book if possible.
        info = guest_info_retriever(task)
        parts.append(info)

    answer = "🎩 Alfred's answer:\n" + "\n\n".join(parts)
    print(f"Final answer: {answer}")
    return answer


def run_smolagents(task: str) -> str:
    """Real smolagents CodeAgent — needs HF_TOKEN + paid Inference credits/PRO."""
    if CodeAgent is None:
        raise RuntimeError("smolagents is not installed in this environment.")
    token = os.environ.get("HF_TOKEN")
    if not token:
        token_path = os.path.expanduser("~/.cache/huggingface/token")
        if os.path.exists(token_path):
            token = open(token_path).read().strip()
    if not token:
        raise RuntimeError("Set HF_TOKEN to run the real smolagents agent.")
    agent = CodeAgent(
        tools=list(TOOLS),
        model=InferenceClientModel(model_id="Qwen/Qwen2.5-Coder-32B-Instruct", token=token),
        add_base_tools=True,
        planning_interval=3,
    )
    return agent.run(task)


def run_ui():
    """Gradio chat UI over the local (no-key) loop."""
    import gradio as gr

    def chat(message, history):
        return run_local(message)

    demo = gr.ChatInterface(
        fn=chat,
        title="🎩 Alfred — Gala Agent (Unit 3 Agentic RAG)",
        description=(
            "Ask about a gala guest (Ada Lovelace, Nikola Tesla, Marie Curie), "
            "the weather for the fireworks, or an author's most popular Hub model. "
            "Local mode — no key needed. Dummy weather data."
        ),
        examples=[
            "Tell me about Lady Ada Lovelace",
            "What's the weather like in Paris tonight? Will it be suitable for fireworks?",
            "What is the most popular model by Qwen?",
        ],
    )
    demo.launch()


if __name__ == "__main__":
    if "--ui" in sys.argv:
        run_ui()
    else:
        args = [a for a in sys.argv[1:] if a != "--smolagents"]
        task = " ".join(args) or "Tell me about Lady Ada Lovelace"
        if "--smolagents" in sys.argv:
            print(run_smolagents(task))
        else:
            run_local(task)
