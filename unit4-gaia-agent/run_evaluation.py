"""Run the GAIA agent on the 20 Level 1 questions and save answers.

    python run_evaluation.py               # all 20, local loop (no key)
    python run_evaluation.py --limit 3     # first 3 only (smoke test)
    python run_evaluation.py --smolagents  # real CodeAgent (needs paid credits)

Outputs (in this folder):
  answers.json  — [{"task_id": ..., "submitted_answer": ...}] ready for POST /submit
  results.json  — per-question breakdown: question, answer, method, confidence

NOTE: this script does NOT submit anything. POST /submit (which scores and
updates the leaderboard under username Brucedeb88) is a separate step that
Debajyoti must approve. The official score is only known after submitting.
"""
import argparse
import json
import os
import sys

import requests

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from gaia_agent import API_URL, run_local, run_smolagents  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))


def fetch_questions():
    resp = requests.get(f"{API_URL}/questions", timeout=30)
    resp.raise_for_status()
    return resp.json()


def main(argv=None):
    p = argparse.ArgumentParser(description="GAIA evaluation runner")
    p.add_argument("--limit", type=int, default=0)
    p.add_argument("--smolagents", action="store_true")
    p.add_argument("--questions", default=os.path.join(HERE, "questions.json"))
    args = p.parse_args(argv)

    try:
        questions = fetch_questions()
        print(f"Fetched {len(questions)} questions from the scoring API.")
        with open(args.questions, "w") as f:
            json.dump(questions, f, indent=2)
    except Exception as e:  # noqa: BLE001 - fall back to the saved copy
        print(f"API fetch failed ({e}); using saved {args.questions}")
        with open(args.questions) as f:
            questions = json.load(f)

    if args.limit:
        questions = questions[: args.limit]

    answers, results = [], []
    for i, q in enumerate(questions, 1):
        task_id = q.get("task_id", "")
        question = q.get("question", "")
        file_name = q.get("file_name", "")
        print(f"\n{'=' * 20} {i}/{len(questions)} task {task_id[:8]} file={file_name or '-'}")
        try:
            if args.smolagents:
                ans, method = run_smolagents(question, task_id, file_name)
            else:
                ans, method = run_local(question, task_id, file_name)
        except Exception as e:  # noqa: BLE001 - one bad question must not kill the run
            ans, method = "", f"error: {e}"
            print(f"ERROR: {e}")
        confidence = (
            "high" if method in ("reversed text", "operation table", "botany classification")
            else "low" if ("failed" in method or "found nothing" in method or ans == "")
            else "medium"
        )
        answers.append({"task_id": task_id, "submitted_answer": ans})
        results.append({
            "n": i, "task_id": task_id, "question": question,
            "file_name": file_name, "answer": ans, "method": method,
            "confidence": confidence,
        })
        print(f"-> answer={ans!r} [{method} | {confidence}]")

    with open(os.path.join(HERE, "answers.json"), "w") as f:
        json.dump(answers, f, indent=2)
    with open(os.path.join(HERE, "results.json"), "w") as f:
        json.dump(results, f, indent=2)

    answered = sum(1 for a in answers if a["submitted_answer"])
    print(f"\nDone: {answered}/{len(answers)} questions answered, "
          f"{len(answers) - answered} blank.")
    print("Saved answers.json (ready for POST /submit after approval) and results.json.")
    print("NOTE: official score is only known after submitting — not done here.")
    return answers, results


if __name__ == "__main__":
    main()
