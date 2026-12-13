"""Tests for the Unit 3 Gala Agent — all run locally, no key needed."""
from app import run_local
from retriever import load_guests, search_guests
from tools import hub_stats, weather_info, web_search


def test_dataset_has_three_real_guests():
    guests = load_guests()
    assert len(guests) == 3
    names = {g["name"] for g in guests}
    assert names == {"Ada Lovelace", "Dr. Nikola Tesla", "Marie Curie"}


def test_retriever_finds_ada_by_name():
    results = search_guests("Tell me about Lady Ada Lovelace")
    assert results[0]["name"] == "Ada Lovelace"
    assert results[0]["email"] == "ada.lovelace@example.com"
    assert "first computer programmer" in results[0]["description"]


def test_retriever_finds_tesla_by_topic():
    results = search_guests("Dr. Nikola Tesla")
    assert results[0]["name"] == "Dr. Nikola Tesla"
    assert "pigeons" in results[0]["description"]
    assert results[0]["email"] == "nikola.tesla@gmail.com"


def test_retriever_no_match():
    assert search_guests("someone who definitely does not exist zzzqqq") == []


def test_weather_is_deterministic_and_labelled():
    first = weather_info("Paris")
    assert weather_info("Paris") == first  # same place -> same dummy answer
    assert "Paris" in first and "°C" in first


def test_hub_stats_returns_real_model():
    result = hub_stats("Qwen")
    assert "Qwen" in result and "most downloaded model" in result
    assert "downloads" in result


def test_web_search_returns_text():
    result = web_search("Who is the current President of France?")
    assert isinstance(result, str) and len(result) > 0


def test_local_guest_question():
    answer = run_local("Tell me about Lady Ada Lovelace")
    assert "ada.lovelace@example.com" in answer
    assert "first computer programmer" in answer


def test_local_weather_question():
    answer = run_local("What's the weather like in Paris tonight? Fireworks?")
    assert "Weather in Paris" in answer


def test_local_tesla_combo_question():
    answer = run_local(
        "I need to speak with Dr. Nikola Tesla about wireless energy. "
        "Tell me about him."
    )
    assert "nikola.tesla@gmail.com" in answer
    assert "pigeons" in answer
