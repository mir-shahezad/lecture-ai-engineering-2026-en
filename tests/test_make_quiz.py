"""Lecture 06 Implementation homework: make_quiz messages (no LLM or API key used)."""

import pytest

from app.mcp_server import MAX_QUIZ_QUESTIONS, make_quiz


def test_quiz_uses_key_points_and_respects_count():
    quiz = make_quiz(2, 2)
    assert quiz.startswith("Quiz for Lecture 02")
    assert "Q1." in quiz and "Q2." in quiz and "Q3." not in quiz


@pytest.mark.parametrize("lecture", [0, 99])
def test_unknown_lecture_returns_message_listing_valid_ones(lecture):
    message = make_quiz(lecture)
    assert f"Lecture {lecture} is not available" in message
    assert "1, 2, 3" in message


@pytest.mark.parametrize("count", [0, MAX_QUIZ_QUESTIONS + 1])
def test_count_out_of_range_returns_message(count):
    assert f"between 1 and {MAX_QUIZ_QUESTIONS}" in make_quiz(2, count)
