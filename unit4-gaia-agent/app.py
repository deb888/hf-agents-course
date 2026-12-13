"""GAIA agent — Unit 4 final hands-on (Hugging Face AI Agents Course).

Space entry point. Two things you can do here:
  1. Ask one GAIA question — the local-loop agent answers it.
  2. Run Evaluation & Submit All Answers — fetches the 20 Level 1 questions
     from the scoring API, runs the agent on each, and submits the answers
     under your Hugging Face username (login first).

The agent is the local Think -> Act -> Observe loop from gaia_agent.py:
web search, Wikipedia lookup, Python code execution, task-file download,
strict final-answer formatting. No LLM key is needed for it.
The real smolagents CodeAgent path needs paid Inference credits / PRO
(402 Payment Required on a free account, verified 2026-12-13).

Honest limits (verified 2026-12-13):
  - The scoring API's GET /files/{task_id} returns 404 for ALL 5 file
    questions, so those come back blank.
  - No vision / audio / video understanding without an LLM.
"""
import os

import gradio as gr
import pandas as pd
import requests

from gaia_agent import API_URL, run_local

AGENT_CODE = "https://huggingface.co/spaces/Brucedeb88/Unit4_GAIA_Agent/tree/main"


def ask_one(question: str):
    if not question.strip():
        return "Please type a question first.", ""
    ans, method = run_local(question)
    return ans or "(no answer — see method)", method


def run_and_submit_all(profile: gr.OAuthProfile | None):
    if profile is None:
        return "Please log in to Hugging Face with the button first.", None
    username = profile.username
    try:
        questions = requests.get(f"{API_URL}/questions", timeout=30).json()
    except Exception as e:  # noqa: BLE001
        return f"Could not fetch questions: {e}", None

    answers, rows = [], []
    for item in questions:
        task_id = item.get("task_id")
        question = item.get("question", "")
        try:
            ans, method = run_local(question, task_id, item.get("file_name", ""))
        except Exception as e:  # noqa: BLE001
            ans, method = "", f"error: {e}"
        answers.append({"task_id": task_id, "submitted_answer": ans})
        rows.append({"Task ID": task_id, "Question": question[:120], "Answer": ans, "Method": method})

    payload = {"username": username.strip(), "agent_code": AGENT_CODE, "answers": answers}
    try:
        resp = requests.post(f"{API_URL}/submit", json=payload, timeout=120)
        resp.raise_for_status()
        data = resp.json()
        status = (
            f"Submission successful!\nUser: {data.get('username')}\n"
            f"Score: {data.get('score', 'N/A')}% "
            f"({data.get('correct_count', '?')}/{data.get('total_attempted', '?')} correct)\n"
            f"Message: {data.get('message', '')}"
        )
    except Exception as e:  # noqa: BLE001
        status = f"Submission failed: {e}"
    return status, pd.DataFrame(rows)


with gr.Blocks(title="GAIA Agent — Unit 4 Final Assignment") as demo:
    gr.Markdown(
        "# GAIA Agent — Unit 4 Final Hands-On\n"
        "Local-loop agent (no key needed) for the 20 Level 1 GAIA questions. "
        "30%+ is needed for the Certificate of Completion.\n\n"
        "**How to submit:** log in, then click **Run Evaluation & Submit All Answers**. "
        "It fetches the questions, runs the agent, and submits under your username."
    )
    gr.LoginButton()
    with gr.Row():
        q_input = gr.Textbox(label="Ask one GAIA question", lines=3)
        q_out = gr.Textbox(label="Answer", lines=3, interactive=False)
    ask_btn = gr.Button("Ask")
    method_out = gr.Textbox(label="Method", interactive=False)
    ask_btn.click(fn=ask_one, inputs=q_input, outputs=[q_out, method_out])

    run_btn = gr.Button("Run Evaluation & Submit All Answers")
    status_out = gr.Textbox(label="Run Status / Submission Result", lines=5, interactive=False)
    results_table = gr.DataFrame(label="Questions and Agent Answers", wrap=True)
    run_btn.click(fn=run_and_submit_all, outputs=[status_out, results_table])


if __name__ == "__main__":
    demo.launch()
