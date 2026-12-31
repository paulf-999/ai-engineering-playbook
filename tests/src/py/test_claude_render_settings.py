"""Tests for the settings renderer, and that its template and the hooks in src/claude/hooks/ stay in step."""

import json
import re
import subprocess
import sys

import pytest
from _git_repo import isolated_git_repo
from _paths import REPO_ROOT
from _problems import assert_no_problems

SCRIPT = REPO_ROOT / "src" / "py" / "claude_render_settings.py"
sys.path.insert(0, str(SCRIPT.parent))

import claude_render_settings as renderer  # noqa: E402

PROJECT_ONLY_WHEN_ASKED = {"ai_sdlc_workflow/hook_enforcement_done_checks.sh"}
PREFERENCES = {
    "02_preferences/hook_enforcement_plan_review.sh",
    "02_preferences/hook_enforcement_worktree_edits.sh",
}


def _make_repo(tmp_path, hooks):
    """Make a repo that tracks the named hooks under src/claude/hooks/."""
    env = isolated_git_repo(tmp_path)
    for hook in hooks:
        path = tmp_path / renderer.HOOKS_SOURCE / hook
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("#!/bin/bash\n")
    subprocess.run(["git", "add", "src"], cwd=tmp_path, env=env, check=True)
    return tmp_path


def run_renderer(repo, *args):
    """Run the renderer from a repo and return the result."""
    command = [sys.executable, str(SCRIPT), *args]
    return subprocess.run(command, cwd=repo, capture_output=True, text=True, check=False)


def test_the_template_lists_exactly_the_shipped_hooks():
    """Every hook file has a template entry, and every template entry names a hook file."""
    shipped = renderer.shipped_hooks(REPO_ROOT)
    assert shipped, "the repo should ship hooks"
    listed = renderer.named_hooks(renderer.render("/hooks", all_hooks=True, preferences=True), "/hooks")
    assert shipped - listed == set(), f"add these hooks to {renderer.TEMPLATE.name}"
    assert listed - shipped == set(), f"{renderer.TEMPLATE.name} names hooks that don't exist"


def test_each_option_adds_only_its_own_hooks():
    """--all-hooks adds only the done checks hook, and --preferences only the plan review and worktree edits hooks."""

    def named(**options):
        return renderer.named_hooks(renderer.render("/hooks", **options), "/hooks")

    default = named(all_hooks=False, preferences=False)
    assert default == {"ai_sdlc_workflow/hook_enforcement_plan_sections.sh"}
    assert named(all_hooks=True, preferences=False) - default == PROJECT_ONLY_WHEN_ASKED
    assert named(all_hooks=False, preferences=True) - default == PREFERENCES


@pytest.mark.parametrize("hooks_dir", ["/plain/hooks", '/a "quoted" \\\\ path/hooks', "/café & <co>/hooks"])
def test_the_hooks_folder_survives_json_escaping(hooks_dir):
    """Whatever characters the folder's path has, the command names it exactly."""
    commands = [
        hook["command"]
        for entries in renderer.render(hooks_dir, all_hooks=True, preferences=True)["hooks"].values()
        for entry in entries
        for hook in entry["hooks"]
    ]
    assert all(command.startswith(f'bash "{hooks_dir}/') for command in commands), commands


def test_an_unlisted_hook_stops_it(tmp_path):
    """A tracked hook with no template entry exits 1, names the hook and prints no settings."""
    result = run_renderer(_make_repo(tmp_path, ["git/hook_enforcement_new.sh"]), "/hooks")
    assert result.returncode == 1 and result.stdout == "", "it should stop and print nothing"
    assert "no entry for: git/hook_enforcement_new.sh" in result.stderr, result.stderr


def test_hooks_the_repo_doesnt_ship_are_left_out(tmp_path):
    """Only hooks the repo ships are printed, with the deny rules, and a helper beside them needs no entry."""
    shipped = "ai_sdlc_workflow/hook_enforcement_plan_sections.sh"
    result = run_renderer(_make_repo(tmp_path, [shipped, "git/helper.sh"]), "/hooks", "--all-hooks")
    assert result.returncode == 0, result.stderr
    settings = json.loads(result.stdout)
    assert renderer.named_hooks(settings, "/hooks") == {shipped} and list(settings["hooks"]) == ["PreToolUse"]
    assert settings["permissions"]["deny"], "the deny rules should be printed"


def test_a_tracked_hook_deleted_from_the_checkout_isnt_shipped(tmp_path):
    """A hook git tracks but the working tree lacks doesn't count as shipped."""
    repo = _make_repo(tmp_path, ["git/hook_enforcement_new.sh"])
    (repo / renderer.HOOKS_SOURCE / "git" / "hook_enforcement_new.sh").unlink()
    assert renderer.shipped_hooks(repo) == set()


def test_a_failed_git_listing_stops_it(tmp_path):
    """Outside a git repo it exits 1 with git's message, rather than printing settings with every hook left out."""
    result = run_renderer(tmp_path, "/hooks")
    assert result.returncode == 1 and result.stdout == "", "it should stop and print nothing"
    assert "not a git repository" in result.stderr, result.stderr


def is_denied(command):
    """Return whether a Bash deny rule matches the command, with "*" as any text, as Claude Code matches one command."""
    rules = renderer.render("/hooks", all_hooks=False, preferences=False)["permissions"]["deny"]
    patterns = [rule[len("Bash(") : -1] for rule in rules if rule.startswith("Bash(")]
    return any(re.fullmatch(".*".join(map(re.escape, pattern.split("*"))), command, re.DOTALL) for pattern in patterns)


DENIED_COMMANDS = [
    "source .env",
    ". ./.env",
    'source "$PWD/.env"',
    """python3 -c "open('.env')\"""",
    """.venv/bin/python -c 'open("/app/.env")'""",
    "python3 -m dotenv -f .env run",
    "node --env-file=.env app.js",
    """node -e "fs.readFileSync('.env')\"""",
    "bash -c 'source .env && env'",
    "bash -lc 'source .env'",
    "node app.js dotenv_config_path=.env",
    "bash -c 'set -a; source .env; env'",
    r'python3 -c "open(\".env\")"',
    """python3 -c "open('/home/me/.ssh/id_rsa')\"""",
    """node -e "fs.readFileSync('server.key')\"""",
    "sh -c 'cat server.pem'",
    "bash -c 'cat ~/.config/gh/hosts.yml'",
    """python3 -c "open('/home/me/.docker/config.json')\"""",
    """node -e "fs.readFileSync('/home/me/.config/gcloud/application_default_credentials.json')\"""",
    "bash -c 'cat ~/.dbt/profiles.yml'",
    "python3 -c 'sqlite3.connect(\"gcloud/credentials.db\")'",
    "python3 -c 'sqlite3.connect(\"gcloud/access_tokens.db\")'",
    "bash -c 'cat ~/.config/gcloud/legacy_credentials/me/adc.json'",
    "gh auth token --hostname github.com",
    "gh auth status --show-token",
    "gh auth status --active -t",
    "gcloud --quiet auth application-default print-access-token",
    "bash -c 'gh auth token | pbcopy'",
    "rm -rf build",
    "rm -fr build",
    "rm -Rf build",
    "rm -fR build",
    "rm -rvf build",
    "rm -vrf build",
    "rm -r -f build",
    "rm -R -f build",
    "rm -f -r build",
    "rm -f -R build",
    "rm --recursive --force build",
    "rm --force --recursive build",
    "rm build --recursive --force",
    "rm -v -R -f build",
    "rm -Rvf build",
    "rm -rdf build",
    "rm -dRf build",
    "rm -vr -f build",
    "rm -r -vf build",
    "rm -f -vR build",
    "rm -vf -r build",
    "rm -fvr build",
    "rm build -rf",
    "rm -v -r -f build",
]


def test_the_deny_rules_match():
    """Naming .env or a key file, printing a login token, and common forced recursive deletes are all refused."""
    assert_no_problems(DENIED_COMMANDS, lambda command: [] if is_denied(command) else ["no deny rule matches it"])


def test_the_read_rules_end_with_the_example_file():
    """Every secret file has a Read rule, and the .env.example exception, which narrows earlier rules, comes last."""
    rules = renderer.render("/hooks", all_hooks=False, preferences=False)["permissions"]["deny"]
    assert [rule for rule in rules if rule.startswith("Read(")] == [
        "Read(//**/id_rsa)",
        "Read(//**/id_ecdsa)",
        "Read(//**/id_ed25519)",
        "Read(//**/*.pem)",
        "Read(//**/*.key)",
        "Read(//**/credentials.json)",
        "Read(//**/.aws/credentials)",
        "Read(//**/.netrc)",
        "Read(//**/.git-credentials)",
        "Read(//**/*.p12)",
        "Read(//**/*.pfx)",
        "Read(//**/.pypirc)",
        "Read(//**/.kube/config)",
        "Read(//**/gh/hosts.yml)",
        "Read(//**/.docker/config.json)",
        "Read(//**/.dbt/profiles.yml)",
        "Read(//**/application_default_credentials.json)",
        "Read(//**/gcloud/credentials.db)",
        "Read(//**/gcloud/access_tokens.db)",
        "Read(//**/gcloud/legacy_credentials/**)",
        "Read(~/.npmrc)",
        "Read(~/.ssh/**)",
        "Read(//**/*.env)",
        "Read(//**/.env.local)",
        "Read(//**/.env.*.local)",
        "Read(//**/.env.dev)",
        "Read(//**/.env.development)",
        "Read(//**/.env.prod)",
        "Read(//**/.env.production)",
        "Read(//**/.env.staging)",
        "Read(//**/.env.test)",
        "Read(.env)",
        "Read(.env.*)",
        "Read(!.env.example)",
    ]
    assert rules[-1] == "Read(!.env.example)"


EVERYDAY_COMMANDS = [
    "source .env.example",
    """python3 -c "open('.env.example')\"""",
    "python3 -c 'import os; print(os.environ)'",
    "python3 -c 'print({}.keys())'",
    "python3 script.py",
    "node -p 'process.env'",
    "node -e 'console.log(process.env.HOME)'",
    "bash -c 'make test'",
    "bash -c 'dbt run --profiles-dir ~/.dbt'",
    "bash -c 'cat profiles.yml'",
    "gh auth status",
    "gh auth status --hostname github.com",
    "gcloud auth list",
    "bash -c 'gh pr view 1 && docker ps && gcloud config list'",
    "rm -f perf.log",
    "rm -r build",
    "rm -f -v report.txt",
    "rm -d folder",
]


def test_the_deny_rules_leave_everyday_commands_alone():
    """The example file, environment variables, ordinary scripts and plain deletes aren't refused."""
    assert_no_problems(EVERYDAY_COMMANDS, lambda command: ["a deny rule matches it"] if is_denied(command) else [])
