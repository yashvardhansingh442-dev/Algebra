import sys

import pytest

from algebra_tools import cli
from algebra_tools.generator import generate


def _answers(monkeypatch, *replies):
    problem = generate("foundations", "easy", seed=1)
    monkeypatch.setattr(cli, "generate", lambda topic, difficulty: problem)
    it = iter(replies)
    monkeypatch.setattr("builtins.input", lambda _: next(it).format(a=problem.answer_display()))


def test_scores_right_and_wrong_answers(monkeypatch, capsys):
    _answers(monkeypatch, "{a}", "abc")
    cli.run_quiz("foundations", "easy", 2)
    assert "Score: 1/2" in capsys.readouterr().out


def test_q_quits(monkeypatch, capsys):
    _answers(monkeypatch, "q")
    cli.run_quiz("foundations", "easy", 3)
    assert "Score: 0/0" in capsys.readouterr().out


def test_end_of_input_quits(monkeypatch, capsys):
    def closed(_):
        raise EOFError

    monkeypatch.setattr("builtins.input", closed)
    cli.run_quiz("foundations", "easy", 3)
    assert "Score: 0/0" in capsys.readouterr().out


def test_main_runs_quiz(monkeypatch, capsys):
    _answers(monkeypatch, "{a}")
    monkeypatch.setattr(sys, "argv", ["algebra", "--count", "1"])
    cli.main()
    assert "Score: 1/1" in capsys.readouterr().out


def test_main_rejects_zero_count(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["algebra", "--count", "0"])
    with pytest.raises(SystemExit) as error:
        cli.main()
    assert error.value.code == 1
