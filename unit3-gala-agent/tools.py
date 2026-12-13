"""Gala tools — Unit 3 Agentic RAG (Hugging Face AI Agents Course).

Three tools, following the course's tools page (smolagents tab):
- weather_info: dummy weather for a location (the course uses a dummy
  weather API here on purpose; this version picks deterministically from
  the location name so the same question always gives the same answer).
- hub_stats: most-downloaded model by an author on the Hugging Face Hub
  (real data via huggingface_hub list_models).
- web_search: DuckDuckGo web search via smolagents' DuckDuckGoSearchTool.

Implementation here is my own, written for this repo.
"""
import hashlib

try:
    from smolagents import DuckDuckGoSearchTool, tool
except ImportError:  # pragma: no cover - venv has smolagents installed
    DuckDuckGoSearchTool = None  # type: ignore

    def tool(fn):  # type: ignore
        return fn


_WEATHER = [
    {"condition": "Rainy", "temp_c": 15},
    {"condition": "Clear", "temp_c": 25},
    {"condition": "Windy", "temp_c": 20},
]


@tool
def weather_info(location: str) -> str:
    """Fetches dummy weather information for a given location.
    Args:
        location: The location to get weather information for.
    """
    # Dummy data (course design) — picked deterministically from the
    # location so tests and repeated runs agree. NOT a real forecast.
    pick = int(hashlib.md5(location.strip().lower().encode()).hexdigest(), 16)
    data = _WEATHER[pick % len(_WEATHER)]
    return f"Weather in {location}: {data['condition']}, {data['temp_c']}°C"


@tool
def hub_stats(author: str) -> str:
    """Fetches the most downloaded model from a specific author on the Hugging Face Hub.
    Args:
        author: The username of the model author/organization to find models from.
    """
    try:
        from huggingface_hub import list_models

        # huggingface_hub 2.x: no `direction` argument (downloads sort is
        # descending by default); the course template used direction=-1.
        models = list(list_models(author=author, sort="downloads", limit=1))
        if models:
            model = models[0]
            return (
                f"The most downloaded model by {author} is {model.id} "
                f"with {model.downloads:,} downloads."
            )
        return f"No models found for author {author}."
    except Exception as e:  # network / API errors -> honest message, no crash
        return f"Error fetching models for {author}: {e}"


@tool
def web_search(query: str) -> str:
    """Searches the web with DuckDuckGo and returns a short summary of the results.
    Args:
        query: The question or topic to search the web for.
    """
    if DuckDuckGoSearchTool is None:
        return "Web search is unavailable: DuckDuckGoSearchTool is not installed."
    try:
        return str(DuckDuckGoSearchTool()(query))
    except Exception as e:
        return f"Web search unavailable right now: {e}"
