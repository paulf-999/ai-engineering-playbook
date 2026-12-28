"""Tests for the behaviour evals runner's scenario selection, scratch repo setup and transcript, without a live run."""

import importlib
import json
import sys

import pytest
from _paths import REPO_ROOT

# The runner imports the shared eval helpers by name, as it does when run as a script
sys.path.insert(0, str(REPO_ROOT / "src" / "py"))
runner = importlib.import_module("claude_run_behaviour_evals")


def test_load_scenarios_keeps_only_behaviour_ones(tmp_path):
    """Only scenarios with behaviour: true are run."""
    evals = {"evals": [{"name": "tagged", "behaviour": True}, {"name": "untagged"}]}
    (tmp_path / "evals.yaml").write_text(json.dumps(evals))
    assert [s["name"] for s in runner.load_scenarios(tmp_path)] == ["tagged"]


def test_session_id_of_reads_the_init_event():
    """A confirm_reply resumes the session named by the first event that carries an ID."""
    events = [{"type": "system", "subtype": "init", "session_id": "abc"}, {"type": "assistant"}]
    assert runner.session_id_of(events) == "abc"


def test_load_scenarios_records_the_file_agent(tmp_path):
    """A scenario from an agent's evals.yaml carries that agent's name, so its run: block goes to the agent."""
    evals = {"agent_name": "code-reviewer", "evals": [{"name": "tagged", "behaviour": True}]}
    (tmp_path / "evals.yaml").write_text(json.dumps(evals))
    assert runner.load_scenarios(tmp_path)[0]["agent"] == "code-reviewer"


def test_patterns_match_every_line_of_claude_text():
    """Patterns see all of Claude's multi-line text, and a must_not_match pattern fails when it matches."""
    reply = {"type": "assistant", "message": {"content": [{"type": "text", "text": "Verdict\n\n## Fix\nrange(n)"}]}}
    text = runner.claude_text([("Review this diff", [reply])])
    results = runner.pattern_results([r"(?s)Verdict.*## Fix", "absent"], text)
    assert [result["pass"] for result in results] == [True, False]
    results = runner.pattern_results(["range", "absent"], text, must_match=False)
    assert [result["pass"] for result in results] == [False, True]


def test_main_runs_only_the_scenario_named_by_case(monkeypatch, capsys):
    """CASE=<name> runs that scenario alone, so a change can be checked without the full run."""
    monkeypatch.setenv("CASE", "b")
    monkeypatch.setattr(runner.shutil, "which", lambda _: "claude")
    monkeypatch.setattr(runner, "load_scenarios", lambda _: [{"name": "a"}, {"name": "b"}])
    monkeypatch.setattr(runner, "run_scenario", lambda *_: ([], None))
    with pytest.raises(SystemExit) as result:
        runner.main()
    assert result.value.code == 0, "a passing scenario should exit 0"
    output = capsys.readouterr().out
    assert "PASS  b" in output and "PASS  a" not in output, f"expected only scenario b to run: {output}"


def test_main_keeps_scenario_names_out_of_the_scratch_folders(monkeypatch):
    """Claude sees its folder's path, so each scenario gets its own folder whose name doesn't hint at the answer."""
    folders = []
    monkeypatch.delenv("CASE", raising=False)
    monkeypatch.setattr(runner.shutil, "which", lambda _: "claude")
    monkeypatch.setattr(runner, "load_scenarios", lambda _: [{"name": "marks_it_built"}, {"name": "stops"}])
    monkeypatch.setattr(runner, "run_scenario", lambda _, repo_dir: folders.append(str(repo_dir)) or ([], None))
    with pytest.raises(SystemExit):
        runner.main()
    assert len(set(folders)) == 2, f"expected a folder per scenario: {folders}"
    assert not any(name in folder for folder in folders for name in ("marks_it_built", "stops")), folders


def test_main_reports_a_crashed_scenario_and_runs_the_rest(monkeypatch, capsys):
    """One scenario crashing, such as on a timeout, fails that scenario alone, and the run exits 1."""

    def run(scenario, _):
        if scenario["name"] == "crashes":
            raise TimeoutError("took too long")
        return [], None

    monkeypatch.delenv("CASE", raising=False)
    monkeypatch.setattr(runner.shutil, "which", lambda _: "claude")
    monkeypatch.setattr(runner, "load_scenarios", lambda _: [{"name": "crashes"}, {"name": "works"}])
    monkeypatch.setattr(runner, "run_scenario", run)
    with pytest.raises(SystemExit) as result:
        runner.main()
    output = capsys.readouterr().out
    assert result.value.code == 1, "a crashed scenario should fail the run"
    assert "FAIL  crashes: TimeoutError: took too long" in output and "PASS  works" in output, output
