"""Tests for matcher.py. Run with:  pytest"""

from types import SimpleNamespace

import matcher
from matcher import compare, extract_skills


def test_finds_simple_skills_ignoring_case():
    assert extract_skills("I know PYTHON and Git.") == {"python", "git"}


def test_java_is_not_found_inside_javascript():
    assert extract_skills("I write JavaScript.") == {"javascript"}


def test_sql_is_found_through_alias_but_not_inside_other_words():
    assert extract_skills("I use MySQL.") == {"sql"}


def test_skills_with_symbols():
    assert extract_skills("Experience with C++ and C#.") == {"c++", "c#"}


def test_alias_maps_to_main_skill():
    assert extract_skills("Worked with ML and sklearn") == {"machine learning", "scikit-learn"}


def test_common_words_are_not_skills():
    # "rest" and "agents" are normal English words, not skills
    assert extract_skills("The rest of the day, insurance agents called.") == set()


def test_compare_score_and_lists():
    cv = "Python, Git"
    job = "We need Python, Git, Docker and SQL."
    result = compare(cv, job)
    assert result["matched"] == ["git", "python"]
    assert result["missing"] == ["docker", "sql"]
    assert result["score"] == 50


def test_compare_with_no_known_skills_in_job_gives_zero():
    assert compare("Python", "Nice office with free coffee")["score"] == 0


def test_main_reports_missing_file(capsys, tmp_path):
    code = matcher.main([str(tmp_path / "nope.txt"), str(tmp_path / "nope2.txt")])
    assert code == 1
    assert "File not found" in capsys.readouterr().err


def test_llm_mode_without_key_gives_a_clear_message(monkeypatch):
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    fake_module = SimpleNamespace()  # pretend the anthropic package is installed
    monkeypatch.setitem(__import__("sys").modules, "anthropic", fake_module)
    result = {"matched": [], "missing": []}
    assert "No API key" in matcher.llm_suggestions("cv", "job", result)


def test_llm_mode_sends_the_prompt_and_returns_the_answer(monkeypatch):
    """Uses a fake client, so no internet or API key is needed."""
    sent = {}

    class FakeClient:
        class messages:
            @staticmethod
            def create(**kwargs):
                sent.update(kwargs)
                return SimpleNamespace(content=[SimpleNamespace(text="fake advice")])

    monkeypatch.setenv("ANTHROPIC_API_KEY", "test-key")
    monkeypatch.setitem(
        __import__("sys").modules, "anthropic", SimpleNamespace(Anthropic=lambda: FakeClient)
    )
    result = {"matched": ["python"], "missing": ["docker"]}
    answer = matcher.llm_suggestions("my cv", "my job", result)

    assert answer == "fake advice"
    prompt = sent["messages"][0]["content"]
    assert "docker" in prompt and "my cv" in prompt and "Never invent experience" in prompt
