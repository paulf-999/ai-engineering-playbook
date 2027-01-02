"""Tests for the cloud environment setup script, with stand-in curl and uv commands so nothing is downloaded."""

import os
import subprocess

import pytest
from _paths import REPO_ROOT
from _stubs import write_stub

SCRIPT = REPO_ROOT / "docs/guides/claude/cloud_environments/cloud_environment_setup.sh"

# writes a zip holding a fake terraform, then a checksum file that matches it unless BAD_CHECKSUM is set
CURL_STUB = """#!/usr/bin/env python3
import hashlib, os, pathlib, sys, zipfile
url, target = sys.argv[2], pathlib.Path(sys.argv[4])
if url.endswith(".zip"):
    with zipfile.ZipFile(target, "w") as archive:
        archive.writestr("terraform", "#!/bin/bash\\necho stand-in terraform\\n")
else:
    archive = next(target.parent.glob("*.zip"))
    digest = "0" * 64 if os.environ.get("BAD_CHECKSUM") else hashlib.sha256(archive.read_bytes()).hexdigest()
    target.write_text(f"{digest}  {archive.name}\\n")
"""
# logs each install, fails for the package FAIL_PACKAGE names, and otherwise adds a fake dbt
UV_STUB = """#!/bin/bash
echo "$*" >> "${UV_LOG}"
if [[ -n "${FAIL_PACKAGE:-}" && "$*" == *" ${FAIL_PACKAGE}=="* ]]; then exit 1; fi
printf '#!/bin/bash\\necho stand-in dbt\\n' > "${UV_TOOL_BIN_DIR}/dbt"
chmod +x "${UV_TOOL_BIN_DIR}/dbt"
"""


def run_setup(tmp_path, airflow_version="", **extra_env):
    """Run the script with the given Airflow version, and return its result and the log of uv's installs."""
    stubs, bin_dir, log = tmp_path / "stubs", tmp_path / "bin", tmp_path / "uv.log"
    stubs.mkdir()
    bin_dir.mkdir()
    log.touch()
    write_stub(stubs / "curl", CURL_STUB)
    write_stub(stubs / "uv", UV_STUB)
    script = SCRIPT.read_text()
    assert script.count('\nAIRFLOW_VERSION=""') == 1, "Airflow should be off until someone sets its version"
    script = script.replace('\nAIRFLOW_VERSION=""', f'\nAIRFLOW_VERSION="{airflow_version}"')
    env = {**os.environ, "PATH": f"{stubs}:{os.environ['PATH']}", "BIN_DIR": str(bin_dir), "UV_LOG": str(log)}
    result = subprocess.run(
        ["bash", "-c", script], env={**env, **extra_env}, capture_output=True, text=True, check=False
    )
    return result, log.read_text()


def test_clean_run_installs_every_tool_but_airflow(tmp_path):
    """A clean run installs Terraform and each Python tool, and leaves Airflow out."""
    result, installs = run_setup(tmp_path)
    assert result.returncode == 0, result.stderr
    assert "stand-in terraform" in result.stdout, "Terraform should be installed and run"
    for package in ("dbt-core", "dbt-snowflake", "sqlfluff", "pre-commit", "shellcheck-py"):
        assert f" {package}==" in installs, f"{package} should be installed"
    assert "airflow" not in installs, "Airflow should be off by default"


def test_bad_checksum_stops_before_installing(tmp_path):
    """A Terraform download that doesn't match its checksum stops the script, and isn't installed."""
    result, installs = run_setup(tmp_path, BAD_CHECKSUM="1")
    assert result.returncode != 0, "a bad checksum should fail the script"
    assert not (tmp_path / "bin" / "terraform").exists(), "an unverified Terraform shouldn't be installed"
    assert not installs, "nothing should install after a bad checksum"


@pytest.mark.parametrize(
    ("package", "stops"),
    [
        pytest.param("dbt-core", True, id="required_stops"),
        pytest.param("sqlfluff", False, id="optional_warns"),
        pytest.param("apache-airflow-core", False, id="airflow_warns"),
    ],
)
def test_failed_install(tmp_path, package, stops):
    """A failed required tool stops the script, while a failed optional one is named in a warning."""
    result, _ = run_setup(tmp_path, airflow_version="3.4.1", FAIL_PACKAGE=package)
    assert (result.returncode != 0) == stops, result.stderr
    assert (f"WARNING: {package}==" in result.stderr) != stops, result.stderr


def test_airflow_uses_its_constraints_file(tmp_path):
    """Setting a version installs Airflow with the constraints file for that version and Python."""
    result, installs = run_setup(tmp_path, airflow_version="3.4.1")
    assert result.returncode == 0, result.stderr
    assert " apache-airflow-core==3.4.1 " in installs, "Airflow should be installed"
    assert "/constraints-3.4.1/constraints-3.12.txt" in installs, "Airflow should use its constraints file"
