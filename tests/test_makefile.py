"""Tests for the Makefile's deps target, the virtualenv evals and install set up, and the python test picks."""

import os
import shutil
import subprocess

import pytest
from _paths import REPO_ROOT
from _stubs import write_stub


def fake_python(tmp_path):
    """Put a stand-in python first on PATH that records its arguments, and return (env, log of its calls)."""
    # so the tests install nothing and leave the real git hooks alone, even if the virtualenv guard breaks
    log = tmp_path / "calls.log"
    python = tmp_path / "bin" / "python"
    python.parent.mkdir()
    write_stub(python, '#!/bin/sh\necho "$*" >> "$STUB_LOG"\n')
    path = f"{python.parent}{os.pathsep}{os.environ['PATH']}"
    return {**os.environ, "PATH": path, "STUB_LOG": str(log)}, log


def run_deps(env):
    """Run `make deps` from the repo root with the given environment and return the full result."""
    return subprocess.run(["make", "deps"], cwd=REPO_ROOT, env=env, capture_output=True, text=True, check=False)


def test_deps_stops_without_a_virtualenv(tmp_path):
    """Without VIRTUAL_ENV set, deps exits non-zero, points to the virtualenv setup doc and installs nothing."""
    env, log = fake_python(tmp_path)
    env.pop("VIRTUAL_ENV", None)
    result = run_deps(env)
    assert result.returncode != 0, "make deps should stop without a virtualenv"
    assert "docs/guides/virtualenv_setup.md" in result.stdout, (
        f"expected a pointer to the virtualenv setup doc: {result.stdout}"
    )
    assert not log.exists(), f"make deps ran python without a virtualenv: {log.read_text() if log.exists() else ''}"


def test_deps_installs_with_the_virtualenv_python(tmp_path):
    """With a virtualenv active, deps runs pip and pre-commit through that virtualenv's python."""
    env, log = fake_python(tmp_path)
    env["VIRTUAL_ENV"] = str(tmp_path)

    result = run_deps(env)

    assert result.returncode == 0, f"make deps should succeed in a virtualenv: {result.stdout}{result.stderr}"
    assert log.read_text().splitlines() == ["-m pip install -r requirements.txt", "-m pre_commit install"], (
        "deps should install requirements, then the git hooks, through the virtualenv's python"
    )


@pytest.mark.parametrize(
    ("target", "package", "run"),
    [
        ("evals", "pyyaml", "{venv}/bin/python src/py/claude_run_trigger_evals.py"),
        ("install", "jinja2", 'RENDER_PYTHON="{venv}/bin/python" bash src/sh/claude_install_config.sh'),
    ],
    ids=["evals", "install"],
)
def test_a_target_creates_its_virtualenv_once_and_runs_with_its_python(tmp_path, target, package, run):
    """On first use, evals and install each create the virtualenv with one pinned package, then reuse it once ready."""
    venv = tmp_path / "venv"

    def dry_run():
        """Return the commands `make -n` would run for the target, with its virtualenv at venv."""
        command = ["make", "-n", target, f"EVALS_VENV={venv}"]
        return subprocess.run(command, cwd=REPO_ROOT, capture_output=True, text=True, check=True).stdout

    first = dry_run()
    assert f"test -x {venv}/bin/python || python3 -m venv {venv}" in first, "never rebuild over an existing virtualenv"
    assert f"grep -i '^{package}==' requirements.txt" in first, "only the pinned package should be installed"
    assert run.format(venv=venv) in first, "it should run with the virtualenv's python"
    venv.mkdir()
    (venv / f".{target}_ready").touch()
    ready = dry_run()
    assert "-m venv" not in ready and "pip install" not in ready, "a ready virtualenv should be reused"
    assert run.format(venv=venv) in ready, "it should still run with the virtualenv's python"


def stub_python(folder, has_pytest=True):
    """Put a stand-in python in folder that logs its path when it runs the tests, with or without pytest."""
    folder.mkdir(parents=True)
    option = "echo --numprocesses" if has_pytest else "exit 1"
    text = f'#!/bin/sh\ncase "$*" in *--help) {option} ;; "-m pytest") echo "$0" >> "$STUB_LOG" ;; esac\n'
    return write_stub(folder / "python", text)


@pytest.mark.parametrize("active_has_pytest", [True, False], ids=["active_python", "main_checkout_venv"])
def test_test_in_a_worktree_finds_a_python_with_pytest(tmp_path, active_has_pytest):
    """make test uses the active python if it has pytest, or else the main checkout's .venv, even in a worktree."""
    main, worktree, log = tmp_path / "main", tmp_path / "worktree", tmp_path / "calls.log"
    main.mkdir()
    shutil.copy(REPO_ROOT / "Makefile", main)
    identity = ["-c", "user.name=Test", "-c", "user.email=test@example.invalid"]
    for args in (["init", "-q"], ["add", "Makefile"], [*identity, "commit", "-qm", "x"]):
        subprocess.run(["git", *args], cwd=main, check=True)
    subprocess.run(["git", "worktree", "add", "-q", str(worktree)], cwd=main, check=True)
    active = stub_python(tmp_path / "bin", has_pytest=active_has_pytest)
    shared = stub_python(main.resolve() / ".venv" / "bin")
    path = f"{active.parent}{os.pathsep}{os.environ['PATH']}"
    env = {**os.environ, "PATH": path, "STUB_LOG": str(log)}

    result = subprocess.run(["make", "test"], cwd=worktree, env=env, capture_output=True, text=True, check=False)

    assert result.returncode == 0, f"make test should find a python with pytest: {result.stdout}{result.stderr}"
    assert log.read_text().splitlines() == [str(active if active_has_pytest else shared)], "the wrong python ran"
