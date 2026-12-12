"""Alfred — Unit 1 first agent (Hugging Face AI Agents Course).

Course idea: Alfred the butler plans a party at Wayne Manor.
He follows Think -> Act -> Observe, using tools.

Two ways to run:
  1. No key needed:  python alfred.py "Prepare a formal menu for the party"
     Uses a small deterministic local loop that shows the same
     Thought / Action / Observation steps, calling the real tools.
  2. With a Hugging Face token:  HF_TOKEN=... python alfred.py --smolagents "..."
     Uses the real smolagents CodeAgent + InferenceClientModel,
     exactly like the course's Alfred example.
"""
import os
import re
import sys
from datetime import datetime, timedelta

try:
    from smolagents import CodeAgent, InferenceClientModel, tool
except ImportError:  # pragma: no cover - venv has smolagents installed
    CodeAgent = InferenceClientModel = None

    def tool(fn):  # type: ignore
        return fn


MENUS = {
    "casual": "Pizza, snacks, and drinks.",
    "formal": "3-course dinner with wine and dessert.",
    "superhero": "Buffet with high-energy and healthy food.",
}


@tool
def suggest_menu(occasion: str) -> str:
    """Suggests a menu based on the occasion.
    Args:
        occasion: The type of occasion. Allowed values: 'casual', 'formal', 'superhero'.
    """
    return MENUS.get(occasion.lower(), "Custom menu for the butler.")


@tool
def party_ready_time(minutes: int) -> str:
    """Calculates when the party will be ready if preparation starts now.
    Args:
        minutes: Total preparation time in minutes.
    """
    ready = datetime.now() + timedelta(minutes=int(minutes))
    return ready.strftime("%H:%M")


@tool
def count_guests(guest_list: str) -> str:
    """Counts how many guests are on the list.
    Args:
        guest_list: Guest names separated by commas.
    """
    names = [g.strip() for g in guest_list.split(",") if g.strip()]
    return f"{len(names)} guests: {', '.join(names)}"


TOOLS = {"suggest_menu": suggest_menu, "party_ready_time": party_ready_time,
         "count_guests": count_guests}


def run_local(task: str) -> str:
    """Deterministic Think-Act-Observe loop (no LLM / no key needed)."""
    print(f"Task: {task}\n")
    occasion = "formal" if "formal" in task.lower() else \
        "superhero" if "superhero" in task.lower() else "casual"
    # e.g. "30 + 60 + 45 + 45 minutes" -> total preparation time
    minutes = sum(int(n) for n in re.findall(r"(\d+)", task)) if "min" in task.lower() else 180

    print("Thought: I need a menu for the occasion, then the ready time.")
    print(f"Action: suggest_menu(occasion='{occasion}')")
    menu = suggest_menu(occasion)
    print(f"Observation: {menu}\n")

    print("Thought: Now work out when everything will be ready.")
    print(f"Action: party_ready_time(minutes={minutes})")
    ready = party_ready_time(minutes)
    print(f"Observation: ready at {ready}\n")

    answer = f"Alfred's plan: {menu} Everything will be ready at {ready}."
    print(f"Final answer: {answer}")
    return answer


def run_smolagents(task: str) -> str:
    """Real smolagents CodeAgent — needs HF_TOKEN (Serverless Inference API)."""
    if CodeAgent is None:
        raise RuntimeError("smolagents is not installed in this environment.")
    token = os.environ.get("HF_TOKEN")
    if not token:
        raise RuntimeError("Set HF_TOKEN to run the real smolagents agent.")
    agent = CodeAgent(
        tools=[suggest_menu, party_ready_time, count_guests],
        model=InferenceClientModel(token=token),
    )
    return agent.run(task)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--smolagents"]
    task = " ".join(args) or "Prepare a formal menu for the party. Tasks take 30 + 60 + 45 + 45 minutes."
    if "--smolagents" in sys.argv:
        print(run_smolagents(task))
    else:
        run_local(task)
