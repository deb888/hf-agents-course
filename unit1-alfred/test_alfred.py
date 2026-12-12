"""Tests for the Unit 1 Alfred example. Run: python -m pytest test_alfred.py -q"""
import re

from alfred import count_guests, party_ready_time, run_local, suggest_menu


def test_suggest_menu_known_occasions():
    assert "Pizza" in suggest_menu("casual")
    assert "3-course" in suggest_menu("formal")
    assert "Buffet" in suggest_menu("superhero")


def test_suggest_menu_unknown_occasion():
    assert suggest_menu("alien") == "Custom menu for the butler."


def test_count_guests():
    assert count_guests("Bruce, Diana, Clark") == "3 guests: Bruce, Diana, Clark"
    assert count_guests("") == "0 guests: "


def test_party_ready_time_format():
    assert re.fullmatch(r"\d{2}:\d{2}", party_ready_time(60))


def test_local_loop_runs_and_answers():
    answer = run_local("Prepare a formal menu for the party. Tasks take 30 + 60 minutes.")
    assert "3-course" in answer and "ready at" in answer
