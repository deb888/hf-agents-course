"""Guest RAG retriever — Unit 3 Agentic RAG (Hugging Face AI Agents Course).

Loads the real course dataset ``agents-course/unit3-invitees`` (3 guests:
Ada Lovelace, Dr. Nikola Tesla, Marie Curie — no invented guest data) and
retrieves the most relevant guest(s) for a query with BM25 keyword search
(rank_bm25). No embeddings and no paid inference needed, so it works
fully offline once the dataset is cached.

Course idea followed: BM25Retriever over guest Documents, top-3 results,
tool name ``guest_info_retriever``. Implementation here is my own, written
for this repo (the course template Space uses langchain BM25Retriever;
here rank_bm25 keeps the dependency list small).
"""
import re

try:
    from smolagents import tool
except ImportError:  # pragma: no cover - venv has smolagents installed
    def tool(fn):  # type: ignore
        return fn

DATASET_ID = "agents-course/unit3-invitees"

_GUESTS = None  # lazy-loaded list of guest dicts


def _tokenize(text: str):
    return re.findall(r"[a-z0-9]+", text.lower())


def load_guests():
    """Load the real guest list from the Hugging Face dataset (cached locally)."""
    global _GUESTS
    if _GUESTS is not None:
        return _GUESTS
    from datasets import load_dataset

    ds = load_dataset(DATASET_ID, split="train")
    _GUESTS = [
        {
            "name": row["name"],
            "relation": row["relation"],
            "description": row["description"],
            "email": row["email"],
        }
        for row in ds
    ]
    return _GUESTS


def format_guest(guest: dict) -> str:
    return "\n".join(
        [
            f"Name: {guest['name']}",
            f"Relation: {guest['relation']}",
            f"Description: {guest['description']}",
            f"Email: {guest['email']}",
        ]
    )


def search_guests(query: str, top_k: int = 3):
    """Return the top_k most relevant guests for a query (BM25 + name match).

    An exact name mention in the query always wins, so "Tell me about
    Lady Ada Lovelace" returns Ada first even if another guest's
    description shares words with the query.
    """
    guests = load_guests()
    q = query.lower()
    # 1. Exact name match first (e.g. "ada lovelace" in the query).
    named = [g for g in guests if g["name"].lower() in q]
    if named:
        rest = [g for g in guests if g not in named]
        return (named + rest)[:top_k]
    # 2. BM25 over name + relation + description + email.
    from rank_bm25 import BM25Okapi

    corpus = [
        _tokenize(f"{g['name']} {g['relation']} {g['description']} {g['email']}")
        for g in guests
    ]
    bm25 = BM25Okapi(corpus)
    scores = bm25.get_scores(_tokenize(query))
    ranked = sorted(range(len(guests)), key=lambda i: scores[i], reverse=True)
    if not ranked or scores[ranked[0]] <= 0:
        return []
    return [guests[i] for i in ranked[:top_k]]


@tool
def guest_info_retriever(query: str) -> str:
    """Retrieves detailed information about gala guests based on their name or relation.
    Args:
        query: The name or relation of the guest you want information about.
    """
    results = search_guests(query)
    if results:
        return "\n\n".join(format_guest(g) for g in results)
    return "No matching guest information found."


def load_guest_dataset():
    """Course-compatible helper: load the dataset and return the retriever tool."""
    load_guests()
    return guest_info_retriever
