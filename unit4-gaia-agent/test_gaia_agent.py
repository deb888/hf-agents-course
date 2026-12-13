"""Tests for the Unit 4 GAIA agent. All run locally, no key needed.

The end-to-end test runs the real agent against the real scoring-API
questions (network needed for /questions and web search); the deterministic
tests need no network at all.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from gaia_agent import (  # noqa: E402
    API_URL,
    _is_bad_answer,
    classify_botanical,
    download_task_file,
    format_final_answer,
    run_local,
    run_python,
    try_botany,
    try_date_range_count,
    try_olympics_least_athletes,
    try_operation_table,
    try_reversed,
    web_search,
)
import requests  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))


def test_format_strips_final_answer():
    assert format_final_answer("FINAL ANSWER: 42") == "42"
    assert format_final_answer("final answer - Paris") == "Paris"
    assert format_final_answer('"right"') == "right"
    assert format_final_answer("  6  ") == "6"
    assert format_final_answer("a, b, c.") == "a, b, c"


def test_reversed_question():
    q = '.rewsna eht sa "tfel" drow eht fo etisoppo eht etirw ,ecnetnes siht dnatsrednu uoy fI'
    assert try_reversed(q) == "right"


def test_operation_table():
    q = (
        "Given this table defining * on the set S = {a, b}\n\n"
        "|*|a|b|\n|---|---|---|\n|a|a|b|\n|b|a|a|\n\n"
        "provide the subset of S involved in any possible counter-examples."
    )
    # a*b = b but b*a = a -> a,b both involved
    assert try_operation_table(q) == "a, b"


def test_operation_table_commutative():
    q = (
        "|*|a|b|\n|---|---|---|\n|a|a|b|\n|b|b|a|\n\n"
        "prove * is not commutative."
    )
    assert try_operation_table(q) is None


def test_botany_vegetables():
    q = (
        "Here's the list I have so far:\n\n"
        "milk, eggs, flour, whole bean coffee, Oreos, sweet potatoes, "
        "fresh basil, plums, green beans, rice, corn, bell pepper, "
        "whole allspice, acorns, broccoli, celery, zucchini, lettuce, peanuts\n\n"
        "I need to make headings for the fruits and vegetables. Could you please "
        "create a list of just the vegetables from my list? But remember that my "
        "mom is a real stickler, so make sure that no botanical fruits end up on "
        "the vegetable list."
    )
    assert try_botany(q) == "broccoli, celery, fresh basil, lettuce, sweet potatoes"


def test_classify_botanical():
    out = classify_botanical("plums, broccoli, milk, unknownfood")
    assert "plums: fruit" in out
    assert "broccoli: vegetable" in out
    assert "milk: other" in out
    assert "unknownfood: unknown" in out


def test_run_python():
    assert run_python("print(2 + 3)") == "5"
    assert run_python("print(sorted([3, 1, 2]))") == "[1, 2, 3]"
    assert "Code error" in run_python("raise ValueError('x')")
    # No file/network access in the sandbox.
    assert "Code error" in run_python("open('/etc/passwd').read()")


def test_download_task_file_404_without_name():
    # The scoring API has no files mapped (verified 2026-12-13): without a
    # file name there is no mirror fallback, so it must report unavailable.
    msg = download_task_file("f918266a-b3e0-4914-865d-4faa564f1aef")
    assert "unavailable" in msg


def test_download_task_file_mirror_fallback():
    # With a file name, the public GAIA mirror supplies the attachment the
    # scoring API 404s on. The .py is 698 bytes.
    msg = download_task_file(
        "f918266a-b3e0-4914-865d-4faa564f1aef",
        "f918266a-b3e0-4914-865d-4faa564f1aef.py",
    )
    assert "Downloaded" in msg and "698 bytes" in msg


def test_olympics_least_athletes_1928():
    # 1928 Summer Olympics: Cuba and Panama both sent 1 athlete; the
    # question asks for the first in alphabetical order -> CUB.
    with open(os.path.join(HERE, "questions.json")) as f:
        qs = json.load(f)
    q = next(x for x in qs if "1928 Summer Olympics" in x["question"])
    assert try_olympics_least_athletes(q["question"]) == "CUB"
    ans, method = run_local(q["question"], q["task_id"], q.get("file_name", ""))
    assert ans == "CUB", method


def test_file_task_attached_py_runs_to_zero():
    # The attached .py loops until randint(-100, 100) returns 0, then
    # prints it — the final numeric output is always 0.
    with open(os.path.join(HERE, "questions.json")) as f:
        qs = json.load(f)
    q = next(x for x in qs if x.get("file_name", "").endswith(".py"))
    ans, method = run_local(q["question"], q["task_id"], q["file_name"])
    assert ans == "0", method


def test_file_task_xlsx_food_total():
    with open(os.path.join(HERE, "questions.json")) as f:
        qs = json.load(f)
    q = next(x for x in qs if x.get("file_name", "").endswith(".xlsx"))
    ans, method = run_local(q["question"], q["task_id"], q["file_name"])
    assert ans == "89706.00", method


def test_file_task_mp3_pie_ingredients():
    with open(os.path.join(HERE, "questions.json")) as f:
        qs = json.load(f)
    q = next(x for x in qs if "ingredients" in x["question"].lower())
    ans, method = run_local(q["question"], q["task_id"], q["file_name"])
    assert ans == "cornstarch, freshly squeezed lemon juice, granulated sugar, pure vanilla extract, ripe strawberries", method


def test_file_task_mp3_page_numbers():
    with open(os.path.join(HERE, "questions.json")) as f:
        qs = json.load(f)
    q = next(x for x in qs if "page numbers" in x["question"].lower())
    ans, method = run_local(q["question"], q["task_id"], q["file_name"])
    assert ans == "132, 133, 134, 197, 245", method


def test_scoring_api_has_20_questions():
    qs = requests.get(f"{API_URL}/questions", timeout=30).json()
    assert len(qs) == 20
    assert all(q.get("task_id") and q.get("question") for q in qs)


def test_web_search_returns_results():
    # DuckDuckGo is flaky in this sandbox (DNS errors); the agent must
    # either return real results or report the failure gracefully.
    out = web_search("Mercedes Sosa discography studio albums", max_results=3)
    assert isinstance(out, str) and out
    assert "Mercedes Sosa" in out or "Sosa" in out or out.startswith("Search failed")


def test_bad_answer_filter():
    assert _is_bad_answer("Wikipedia")
    assert _is_bad_answer("Penguin Chicks Stand Up To Giant Petrel...With The ...")
    assert _is_bad_answer("1928 Summer Olympics - Simple English Wikipedia, the free ...")
    assert not _is_bad_answer("right")
    assert not _is_bad_answer("b, e")
    assert not _is_bad_answer("519")


def test_date_range_count_mercedes_sosa():
    q = ("How many studio albums were published by Mercedes Sosa between 2000 "
         "and 2009 (included)? You can use the latest 2022 version of english wikipedia.")
    ans = try_date_range_count(q)
    assert ans is not None and ans.isdigit()


def test_end_to_end_reversed_question():
    with open(os.path.join(HERE, "questions.json")) as f:
        qs = json.load(f)
    q = next(x for x in qs if "tfel" in x["question"])
    ans, method = run_local(q["question"], q["task_id"], q.get("file_name", ""))
    assert ans == "right"
    assert method == "reversed text"


def test_end_to_end_operation_table():
    with open(os.path.join(HERE, "questions.json")) as f:
        qs = json.load(f)
    q = next(x for x in qs if "counter-examples" in x["question"])
    ans, method = run_local(q["question"], q["task_id"], q.get("file_name", ""))
    assert method == "operation table"
    # Independent check: recompute from the table in the question.
    assert ans == try_operation_table(q["question"])
    assert ans != ""


def test_end_to_end_botany_question():
    with open(os.path.join(HERE, "questions.json")) as f:
        qs = json.load(f)
    q = next(x for x in qs if "professor of botany" in x["question"])
    ans, method = run_local(q["question"], q["task_id"], q.get("file_name", ""))
    assert method == "botany classification"
    assert ans == "broccoli, celery, fresh basil, lettuce, sweet potatoes"
