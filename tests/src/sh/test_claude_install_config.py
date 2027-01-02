"""Tests for the install script, which copies src/claude/ into a Claude config directory after a typed 'install'."""

import json
import os
import pty
import re
import shutil
import subprocess
import sys
import tempfile
from functools import cache
from pathlib import Path

import pytest
from _config_files import AUTHORING_TEMPLATES, GIT_ENV, is_preference, tracked_config_files
from _git_repo import isolated_git_repo
from _paths import REPO_ROOT, SCRIPTS_DIR
from _stubs import write_stub

sys.path.insert(0, str(REPO_ROOT / "src" / "py"))

from claude_render_settings import render  # noqa: E402

SCRIPT = SCRIPTS_DIR / "claude_install_config.sh"
SOURCE = REPO_ROOT / "src" / "claude"


# a preference, which installs only when asked for
OUTPUT_FORMAT = "rules/always_on/02_preferences/claude_output_format.md"


@cache
def _make_small_repo():
    """Return a temporary repo with the real CLAUDE.md and hooks and one preference, deleted when the tests exit."""
    # an install's time grows with its file count, so only tests about the full config install all of it
    # those pass cwd=REPO_ROOT, as they check every tracked file, rewritten pointer or preference
    repo = tempfile.TemporaryDirectory()
    root = Path(repo.name)
    env = isolated_git_repo(root)
    for path in ("CLAUDE.md", OUTPUT_FORMAT):
        (root / "src" / "claude" / path).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(SOURCE / path, root / "src" / "claude" / path)
    shutil.copytree(SOURCE / "hooks", root / "src" / "claude" / "hooks")
    subprocess.run(["git", "add", "src/claude"], cwd=root, env=env, check=True)
    return repo


def run_install(target, answer=None, cwd=None, **extra_env):
    """Run the script from cwd, default a small repo, typing answer at a pseudo-terminal, or with none if it is None."""
    cwd = cwd or _make_small_repo().name
    # a temporary home, outside the target, so an install never touches the real saved plans
    with tempfile.TemporaryDirectory() as home:
        env = {**os.environ, **GIT_ENV, "HOME": home, "CLAUDE_CONFIG_DIR": str(target)}
        # the tests' own python, which has Jinja, so no test creates a virtualenv
        env = {**env, "RENDER_PYTHON": sys.executable, **extra_env}
        if answer is None:
            return subprocess.run(
                [str(SCRIPT)], cwd=cwd, env=env, stdin=subprocess.DEVNULL, capture_output=True, text=True, check=False
            )
        # a pseudo-terminal makes [[ -t 0 ]] true, as it is when a person runs make install
        controller, terminal = pty.openpty()
        try:
            os.write(controller, f"{answer}\n".encode())
            return subprocess.run(
                [str(SCRIPT)],
                cwd=cwd,
                env=env,
                stdin=terminal,
                capture_output=True,
                text=True,
                check=False,
                timeout=120,
            )
        finally:
            # controller first, since macOS waits over half a second to close a terminal whose echo is still unread
            os.close(controller)
            os.close(terminal)


def installed_path(source):
    """Return where a src/claude/ file should install: on-demand files in _rules_on_demand/, skills flattened."""
    if source.startswith("rules/on_demand/"):
        return "_rules_" + source.removeprefix("rules/")
    return re.sub(r"^skills/_[^/]+/", "skills/", source)


def installed_files(target):
    """Return every file under the target, as paths relative to it, ignoring backups."""
    return {
        str(path.relative_to(target)) for path in target.rglob("*") if path.is_file() and "backups" not in path.parts
    }


def test_without_a_terminal_nothing_is_installed(tmp_path):
    """With no terminal attached, the script exits 1, says to run it yourself and writes nothing."""
    result = run_install(tmp_path)
    assert result.returncode == 1, f"install should refuse without a terminal:\n{result.stdout}"
    assert "from your own terminal" in result.stdout, "the refusal should say how to run it"
    assert not any(tmp_path.iterdir()), "nothing should be written without a terminal"


def test_a_wrong_answer_cancels(tmp_path):
    """Typing anything other than 'install' cancels with exit 1 and writes nothing."""
    result = run_install(tmp_path, answer="yes")
    assert result.returncode == 1, f"a wrong answer should cancel:\n{result.stdout}"
    assert "nothing changed" in result.stdout, "the cancellation should be reported"
    assert not any(tmp_path.iterdir()), "nothing should be written after cancelling"


def test_the_prompt_names_only_your_own_files_it_would_replace(tmp_path):
    """Your own differing file is named before you confirm, but not an identical one or a copy an install wrote."""
    hook = "hooks/ai_sdlc_workflow/hook_enforcement_plan_sections.sh"
    for path, text in {
        "CLAUDE.md": "my own config\n",
        hook: (SOURCE / hook).read_text(),
        OUTPUT_FORMAT: "an earlier version\n",
        ".playbook_install_manifest": f"{OUTPUT_FORMAT}\n",
    }.items():
        (tmp_path / path).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / path).write_text(text)
    result = run_install(tmp_path, answer="no")
    assert "Replacing 1 of your own file(s)" in result.stdout and "\n  CLAUDE.md\n" in result.stdout, result.stdout
    assert hook not in result.stdout and OUTPUT_FORMAT not in result.stdout, "no other file should be named"
    assert (tmp_path / "CLAUDE.md").read_text() == "my own config\n", "nothing should change before you confirm"


@pytest.fixture(scope="module")
def full_install(tmp_path_factory):
    """Install everything once, preferences included, shared by the tests that only read an install."""
    target = tmp_path_factory.mktemp("full_install")
    result = run_install(target, answer="install", cwd=REPO_ROOT, PREFERENCES="1")
    assert result.returncode == 0, f"install should succeed:\n{result.stdout}{result.stderr}"
    return target


# files an install writes for its own records, beside the config it copies
BOOKKEEPING = {".playbook_install_manifest", ".playbook_install_deny_rules", "settings.json"}


def test_install_copies_every_tracked_file(full_install):
    """Each tracked file, preferences included, and nothing else installs, with on-demand files in _rules_on_demand/ and
    grouped skills flat."""
    sources = tracked_config_files()
    assert sources, "git should list at least one file under src/claude/"
    installed = {installed_path(path): path for path in sources}
    on_disk = installed_files(full_install)
    assert set(installed) <= on_disk, f"missing: {set(installed) - on_disk}"
    expected = {installed_path(path) for path in tracked_config_files(include_preferences=True)}
    assert on_disk - BOOKKEEPING == expected, "PREFERENCES=1 should install everything, preferences included"
    manifest = (full_install / ".playbook_install_manifest").read_text().splitlines()
    assert set(manifest) == expected, "the manifest should list this install"
    for target, source in installed.items():
        copied, original = (full_install / target).read_bytes(), (SOURCE / source).read_bytes()
        if target.endswith(".md"):
            # install corrects the paths of relative links, which their own test checks
            copied, original = (re.sub(rb"\]\(\.\./[^)#\s]+", b"](", text) for text in (copied, original))
        assert copied == original, f"{target} should match {source}"
    assert (full_install / "_rules_on_demand" / "01_standards" / "claude_config" / "guiding_principles.md").is_file(), (
        "on-demand files should install to _rules_on_demand/"
    )
    assert not (full_install / "rules" / "on_demand").exists(), "no on-demand file should install under rules/"
    assert not (full_install / "on_demand").exists(), "no on-demand file should install to on_demand/"
    assert (SOURCE / "skills" / "_git_skills" / "git-create-pr" / "SKILL.md").is_file(), "the repo should group it"
    assert (full_install / "skills" / "git-create-pr" / "SKILL.md").is_file(), "the skill should install flat"
    assert not (full_install / "skills" / "_git_skills").exists(), "no group folder, nor its README, should install"


@pytest.mark.parametrize("install", ["full_install", "default_project_install"])
def test_no_installed_file_points_at_another_on_demand_folder(install, request):
    """Each pointer names _rules_on_demand/, where on-demand files install, never on_demand/ with any other start."""
    target = request.getfixturevalue(install)
    target = target[1] if isinstance(target, tuple) else target
    other_folder = re.compile(rb"(?<!_rules)[`_]on_demand/")
    stale = [
        str(path.relative_to(target))
        for path in target.rglob("*")
        if path.is_file() and "backups" not in path.parts and other_folder.search(path.read_bytes())
    ]
    assert not stale, f"these files name an on_demand/ folder other than _rules_on_demand/: {stale}"


def climbing_links(path):
    """Return each link in a Markdown file that climbs out of its folder, without any #fragment."""
    return re.findall(r"\]\((\.\./[^)#\s]+)", path.read_text())


@pytest.mark.parametrize("install", ["full_install", "default_project_install"])
def test_relative_links_reach_their_targets_once_installed(request, install):
    """Each link that climbs out of its folder leads to where its target installs, whether either file moved or not."""
    target = request.getfixturevalue(install)
    if isinstance(target, tuple):
        # a project install also returns its config directory
        _, target = target
    wrong, checked = [], 0
    for source in tracked_config_files(include_preferences=True):
        path = target / installed_path(source)
        if path.suffix != ".md" or not path.is_file():
            continue
        links = climbing_links(SOURCE / source)
        # a target is compared rather than opened, as a project install leaves some out
        expected = [target / installed_path(os.path.relpath((SOURCE / source).parent / link, SOURCE)) for link in links]
        actual = [Path(os.path.normpath(path.parent / link)) for link in climbing_links(path)]
        checked += len(links)
        if actual != expected:
            wrong.append(source)
    assert checked, "the config should hold links between folders"
    assert not wrong, f"these install with a wrong link: {wrong}"


@pytest.fixture(scope="module")
def upgraded_install(tmp_path_factory):
    """Install once over an older config holding the user's own files and settings, shared by the tests that read it."""
    folder = tmp_path_factory.mktemp("upgraded_install")
    target = folder / "config"
    for path, text in {
        "CLAUDE.md": "my old config\n",
        "memory/note.md": "keep me\n",
        "rules/gone/old.md": "old rule\n",
        "../outside.md": "keep me\n",
        # the first path's file was already deleted, and the second climbs out of the config directory
        ".playbook_install_manifest": "rules/gone.md\n../outside.md\nrules/gone/old.md\n",
        ".playbook_install_deny_rules": json.dumps(["Read(old)"]),
    }.items():
        (target / path).parent.mkdir(parents=True, exist_ok=True)
        (target / path).write_text(text)
    (target / "rules" / "mine").mkdir()
    permissions = {"allow": ["Bash(ls)"], "deny": ["Bash(rm:*)", "Read(old)"]}
    seed_settings(target, target, model="opus", permissions=permissions)

    result = run_install(target, answer="install", PREFERENCES="1")

    assert result.returncode == 0, f"install should succeed:\n{result.stdout}{result.stderr}"
    return target


def test_install_backs_up_overwrites_and_keeps_other_files(upgraded_install):
    """An existing CLAUDE.md that differs is backed up before it's replaced, and files the repo lacks are left alone."""
    backups = list((upgraded_install / "backups").glob("install_*/CLAUDE.md"))
    assert len(backups) == 1 and backups[0].read_text() == "my old config\n", "the old CLAUDE.md should be backed up"
    note = upgraded_install / "memory" / "note.md"
    assert note.read_text() == "keep me\n", "files the repo doesn't have must be untouched"


def test_files_the_repo_removed_are_backed_up_then_removed_and_outside_paths_left_alone(upgraded_install):
    """A manifest path the repo no longer has is backed up and removed, skipping one already gone or outside."""
    target, outside = upgraded_install, upgraded_install.parent / "outside.md"
    assert not (target / "rules" / "gone").exists(), "the file and the folder it emptied should be removed"
    assert (target / "rules" / "mine").is_dir(), "an empty folder the install didn't empty should stay"
    assert outside.read_text() == "keep me\n", "a file outside the config directory must never be removed"
    backups = list((target / "backups").glob("install_*/rules/gone/old.md"))
    assert len(backups) == 1 and backups[0].read_text() == "old rule\n", "the removed file should be backed up first"
    manifest = (target / ".playbook_install_manifest").read_text().splitlines()
    installed = installed_files(target) - BOOKKEEPING - {"memory/note.md"}
    assert set(manifest) == installed, "the manifest should list this install"
    assert (target / "CLAUDE.md").is_file(), "the config should be installed"


# each old data folder, and where an install moves it
DATA_MOVES = {
    "_daily_focus": "_skill_data/claude_daily_focus",
    "_skill_data/daily_focus": "_skill_data/claude_daily_focus",
    "_claude_kaizen": "_skill_data/claude_kaizen",
}


def old_layout(target, daily_focus="_daily_focus"):
    """Write an old config, with daily focus data in the folder given, and return its skills' data by new path."""
    data = {
        daily_focus: {"ideas.md": "an idea\n", "brief_job/logs/job.log": ""},
        "_claude_kaizen": {"locks/nightly": "", "runs.log": "a run\n"},
    }
    files = {f"{old}/{path}": text for old, texts in data.items() for path, text in texts.items()}
    files |= {"_on_demand/old.md": "old rule\n", ".playbook_install_manifest": "_on_demand/old.md\n"}
    for path, text in files.items():
        (target / path).parent.mkdir(parents=True, exist_ok=True)
        (target / path).write_text(text)
    return {f"{DATA_MOVES[old]}/{path}": text for old, texts in data.items() for path, text in texts.items()}


@pytest.mark.parametrize("daily_focus", ["_daily_focus", "_skill_data/daily_focus"])
def test_an_upgrade_ends_with_a_new_installs_layout_and_keeps_skill_data(tmp_path, daily_focus):
    """Upgrading an old layout gives a new install's files, plus each skill's data, moved to its new folder."""
    new, upgraded = tmp_path / "new", tmp_path / "upgraded"
    new.mkdir()
    data = old_layout(upgraded, daily_focus)
    for target in (new, upgraded):
        result = run_install(target, answer="install")
        assert result.returncode == 0, f"install should succeed:\n{result.stdout}{result.stderr}"
    assert installed_files(upgraded) == installed_files(new) | set(data), "only the skills' data should differ"
    assert {path: (upgraded / path).read_text() for path in data} == data, "the data should move unchanged"
    left = [name for name in ("_on_demand", *DATA_MOVES) if (upgraded / name).exists()]
    assert not left, f"no old folder should stay: {left}"


@pytest.mark.parametrize("daily_focus", ["_daily_focus", "_skill_data/daily_focus"])
def test_skill_data_moves_are_listed_before_you_confirm(tmp_path, daily_focus):
    """The prompt names each data folder it would move, and cancelling moves nothing."""
    old_layout(tmp_path, daily_focus)
    result = run_install(tmp_path, answer="no")
    for old in (daily_focus, "_claude_kaizen"):
        assert f"  {old} to {DATA_MOVES[old]}\n" in result.stdout, result.stdout
        assert (tmp_path / old).is_dir(), "nothing should move before you confirm"
        assert not (tmp_path / DATA_MOVES[old]).exists(), "cancelling should create nothing"


@pytest.mark.parametrize("daily_focus", ["_daily_focus", "_skill_data/daily_focus"])
def test_moving_skill_data_never_overwrites(tmp_path, daily_focus):
    """A data folder whose new place exists stays where it is, with a warning, and the other still moves."""
    old_layout(tmp_path, daily_focus)
    newer = tmp_path / "_skill_data" / "claude_daily_focus" / "ideas.md"
    newer.parent.mkdir(parents=True)
    newer.write_text("a newer idea\n")
    result = run_install(tmp_path, answer="install")
    assert result.returncode == 0, f"install should succeed:\n{result.stdout}{result.stderr}"
    assert f"Leaving {daily_focus} where it is" in result.stdout, result.stdout
    assert newer.read_text() == "a newer idea\n", "the data at the new place should be untouched"
    assert (tmp_path / daily_focus / "ideas.md").read_text() == "an idea\n", "the old data should stay"
    assert (tmp_path / "_skill_data" / "claude_kaizen" / "runs.log").is_file(), "the other folder should still move"


def test_only_the_newer_of_two_old_data_folders_moves(tmp_path):
    """With data in both old places, the newer place's moves, and the prompt says the older one stays."""
    old_layout(tmp_path)
    newer = tmp_path / "_skill_data" / "daily_focus" / "ideas.md"
    newer.parent.mkdir(parents=True)
    newer.write_text("a newer idea\n")
    result = run_install(tmp_path, answer="install")
    assert result.returncode == 0, f"install should succeed:\n{result.stdout}{result.stderr}"
    assert "  _skill_data/daily_focus to _skill_data/claude_daily_focus\n" in result.stdout, result.stdout
    assert "Leaving _daily_focus where it is" in result.stdout, result.stdout
    assert (tmp_path / "_skill_data" / "claude_daily_focus" / "ideas.md").read_text() == "a newer idea\n"
    assert (tmp_path / "_daily_focus" / "ideas.md").read_text() == "an idea\n", "the older data should stay"


NEW_TODO = "_skill_data/claude_daily_focus/TODO.md"


@pytest.mark.parametrize(
    ("preferences", "answer", "moves"), [("1", "install", True), ("1", "no", False), ("0", "install", False)]
)
def test_the_todo_list_moves_only_when_preferences_install(tmp_path, preferences, answer, moves):
    """An install with preferences lists the TODO list's move, then makes it, and any other run leaves it alone."""
    (tmp_path / "TODO.md").write_text("my list\n")
    result = run_install(tmp_path, answer=answer, PREFERENCES=preferences)
    assert (f"  TODO.md to {NEW_TODO}\n" in result.stdout) is (preferences == "1"), result.stdout
    place, other = (NEW_TODO, "TODO.md") if moves else ("TODO.md", NEW_TODO)
    assert (tmp_path / place).read_text() == "my list\n", "the list should be unchanged"
    assert not (tmp_path / other).exists(), "there should be one list"


@pytest.mark.parametrize("folder", ["_skill_data/claude_daily_focus", "_skill_data/daily_focus"])
def test_moving_the_todo_list_never_overwrites(tmp_path, folder):
    """A list already in the data folder, or in an old one that moves there, stays, and so does the old list."""
    (tmp_path / "TODO.md").write_text("old list\n")
    (tmp_path / folder).mkdir(parents=True)
    (tmp_path / folder / "TODO.md").write_text("newer list\n")
    result = run_install(tmp_path, answer="install", PREFERENCES="1")
    assert result.returncode == 0, f"install should succeed:\n{result.stdout}{result.stderr}"
    assert (tmp_path / NEW_TODO).read_text() == "newer list\n", "the newer list should be untouched"
    assert (tmp_path / "TODO.md").read_text() == "old list\n", "the old list should stay"


def plan_hook_commands(target, hook_file="hook_enforcement_plan_sections.sh"):
    """Return the ExitPlanMode hook commands in the target's settings.json that run hook_file, default plan sections."""
    settings = json.loads((target / "settings.json").read_text())
    return [
        hook["command"]
        for entry in settings.get("hooks", {}).get("PreToolUse", [])
        if entry.get("matcher") == "ExitPlanMode"
        for hook in entry.get("hooks", [])
        if hook_file in hook.get("command", "")
    ]


def edit_hook_commands(target):
    """Return the PreToolUse hook commands in the target's settings.json that run the worktree edits hook."""
    settings = json.loads((target / "settings.json").read_text())
    return [
        hook["command"]
        for entry in settings.get("hooks", {}).get("PreToolUse", [])
        if entry.get("matcher") == "Edit|Write|NotebookEdit"
        for hook in entry.get("hooks", [])
        if "hook_enforcement_worktree_edits.sh" in hook.get("command", "")
    ]


def stop_hook_commands(target):
    """Return the Stop hook commands in the target's settings.json that run the done checks hook."""
    settings = json.loads((target / "settings.json").read_text())
    return [
        hook["command"]
        for entry in settings.get("hooks", {}).get("Stop", [])
        if "matcher" not in entry
        for hook in entry.get("hooks", [])
        if "hook_enforcement_done_checks.sh" in hook.get("command", "")
    ]


def preference_hook_commands(target):
    """Return the hook commands in the target's settings.json that run a preference's hook."""
    return plan_hook_commands(target, "hook_enforcement_plan_review.sh") + edit_hook_commands(target)


def test_install_registers_the_hooks_and_keeps_existing_settings(upgraded_install):
    """Install adds every shipped hook by absolute path, keeps other settings and backs up the old file."""
    target = upgraded_install
    settings = json.loads((target / "settings.json").read_text())
    assert settings["model"] == "opus" and settings["permissions"]["allow"] == ["Bash(ls)"], "settings must be kept"
    sdlc = f"{target}/hooks/ai_sdlc_workflow"
    assert plan_hook_commands(target) == [f'bash "{sdlc}/hook_enforcement_plan_sections.sh"']
    review = f'bash "{target}/hooks/02_preferences/hook_enforcement_plan_review.sh"'
    assert plan_hook_commands(target, "hook_enforcement_plan_review.sh") == [review]
    assert edit_hook_commands(target) == [f'bash "{target}/hooks/02_preferences/hook_enforcement_worktree_edits.sh"']
    assert stop_hook_commands(target) == [f'bash "{sdlc}/hook_enforcement_done_checks.sh"']
    assert list((target / "backups").glob("install_*/settings.json")), "the old settings.json should be backed up"
    shipped = [hook for entries in settings["hooks"].values() for entry in entries for hook in entry["hooks"]]
    statuses = {hook["command"]: hook["statusMessage"] for hook in shipped if "statusMessage" in hook}
    expected = {review: "Reviewing plan against quality gates"}
    assert statuses == expected, "only the plan review hook should show a status message"


# the deny rules install keeps last in permissions.deny, in order, so the carve-out follows the rules it narrows
DENY_RULES = render("/hooks", all_hooks=True, preferences=True)["permissions"]["deny"]


def test_install_replaces_its_own_deny_rules_and_keeps_the_users(upgraded_install):
    """Install adds its deny rules after the user's own, and removes one it added before but no longer ships."""
    deny = json.loads((upgraded_install / "settings.json").read_text())["permissions"]["deny"]
    assert deny == ["Bash(rm:*)", *DENY_RULES], "the user's rule comes first, then the config's, without the old one"


def test_reinstalling_registers_each_hook_once(tmp_path):
    """A second install leaves exactly one of each hook, and makes no backup of settings.json."""
    run_install(tmp_path, answer="install")
    result = run_install(tmp_path, answer="install")
    assert result.returncode == 0, f"the second install should succeed:\n{result.stdout}{result.stderr}"
    assert len(plan_hook_commands(tmp_path)) == 1, "the plan hook should be registered once"
    assert len(stop_hook_commands(tmp_path)) == 1, "the stop hook should be registered once"
    deny = json.loads((tmp_path / "settings.json").read_text())["permissions"]["deny"]
    assert deny == DENY_RULES, "each deny rule should be added once"
    assert not (tmp_path / "backups").exists(), "an unchanged settings.json should not be backed up"


@pytest.mark.parametrize(
    "original", ['{"hooks": {"PreToolUse": "not a list"}}', '{"permissions": {"deny": "not a list"}}', "{not json"]
)
def test_unmergeable_settings_are_left_alone(tmp_path, original):
    """A settings.json that isn't JSON, or whose hooks or deny rules aren't a list, is kept as it is."""
    (tmp_path / "settings.json").write_text(original)

    result = run_install(tmp_path, answer="install")

    assert result.returncode == 0, f"install should still succeed:\n{result.stdout}{result.stderr}"
    assert (tmp_path / "settings.json").read_text() == original, "an unmergeable settings.json must be unchanged"
    assert "hooks and deny rules weren't updated" in result.stdout, "it should name everything it left out"


@pytest.mark.parametrize("cause", ["an unlisted hook", "no virtualenv"])
def test_settings_that_cant_be_rendered_stop_the_install_before_it_asks(tmp_path, cause):
    """A hook the template lacks, or a missing virtualenv, stops the install with nothing changed, saying why."""
    repo, config, extra = tmp_path / "repo", tmp_path / "config", {}
    repo.mkdir()
    files = {"CLAUDE.md": "config\n"}
    if cause == "an unlisted hook":
        files["hooks/git/hook_enforcement_new.sh"] = "#!/bin/bash\n"
    else:
        extra["RENDER_PYTHON"] = str(tmp_path / ".venv" / "bin" / "python")
    commit_config(repo, isolated_git_repo(repo), files)

    result = run_install(config, answer="install", cwd=repo, **extra)

    assert result.returncode == 1, f"install should stop:\n{result.stdout}"
    named = "hook_enforcement_new.sh" if cause == "an unlisted hook" else extra["RENDER_PYTHON"]
    assert named in result.stderr and "nothing changed" in result.stdout, "it should say why"
    assert "Installing" not in result.stdout and not config.exists(), "nothing should be written"


def test_without_jq_the_files_install_and_settings_are_left_alone(tmp_path):
    """With no jq, the install still copies the files, names the settings it left out and writes no settings.json."""
    # bash reads this before the script runs, and it makes "command -v jq" fail wherever jq lives
    no_jq = tmp_path / "no_jq.sh"
    no_jq.write_text('command() { [[ "$*" != *jq* ]] && builtin command "$@"; }\n')
    config = tmp_path / "config"

    result = run_install(config, answer="install", BASH_ENV=str(no_jq))

    assert result.returncode == 0, f"install should still succeed:\n{result.stdout}{result.stderr}"
    assert "jq isn't installed" in result.stdout, "it should say why the settings weren't added"
    assert "hooks and deny rules weren't updated" in result.stdout, "it should name everything it left out"
    assert (config / "CLAUDE.md").is_file(), "the files should still install"
    assert not (config / "settings.json").exists(), "no settings should be written"


def test_writing_settings_keeps_the_files_mode_and_symlink(tmp_path):
    """A settings.json linked from elsewhere, such as a dotfiles repo, stays a link, and its file keeps its mode."""
    config, dotfiles = tmp_path / "config", tmp_path / "dotfiles.json"
    config.mkdir()
    dotfiles.write_text('{"model": "opus"}')
    dotfiles.chmod(0o600)
    (config / "settings.json").symlink_to("../dotfiles.json")

    result = run_install(config, answer="install")

    assert result.returncode == 0, f"install should succeed:\n{result.stdout}{result.stderr}"
    assert (config / "settings.json").is_symlink(), "settings.json should stay a symlink"
    assert "hooks" in json.loads(dotfiles.read_text()), "the linked file should gain the hooks"
    assert dotfiles.stat().st_mode & 0o777 == 0o600, "the linked file should keep its mode"


# an unrelated PreToolUse hook, which install must keep whatever it does to the plan sections hook
OTHER_HOOK = {"matcher": "Bash", "hooks": [{"type": "command", "command": "bash /my/own/hook.sh"}]}


def seed_settings(target, plan_hook_dir, **others):
    """Write a settings.json with others, OTHER_HOOK and the plan sections hook at an old flat path in plan_hook_dir."""
    plan_hook = {"type": "command", "command": f'bash "{plan_hook_dir}/hooks/hook_enforcement_plan_sections.sh"'}
    settings = {**others, "hooks": {"PreToolUse": [{"matcher": "ExitPlanMode", "hooks": [plan_hook]}, OTHER_HOOK]}}
    (target / "settings.json").write_text(json.dumps(settings))


def pre_tool_use(target):
    """Return the PreToolUse list in the target's settings.json."""
    return json.loads((target / "settings.json").read_text())["hooks"]["PreToolUse"]


def test_install_removes_the_plan_hook_when_it_isnt_shipped(tmp_path):
    """From a repo that doesn't ship the hook, install removes its entry, keeps other hooks and backs up settings."""
    repo = tmp_path / "repo"
    repo.mkdir()
    env = isolated_git_repo(repo)
    (repo / "src" / "claude").mkdir()
    (repo / "src" / "claude" / "CLAUDE.md").write_text("config\n")
    subprocess.run(["git", "add", "src/claude/CLAUDE.md"], cwd=repo, env=env, check=True)
    target = tmp_path / "config"
    target.mkdir()
    seed_settings(target, target)

    result = run_install(target, answer="install", cwd=repo)

    assert result.returncode == 0, f"install should succeed:\n{result.stdout}{result.stderr}"
    assert plan_hook_commands(target) == [], "an unshipped hook should be removed"
    assert pre_tool_use(target) == [OTHER_HOOK], "an unrelated hook must be kept"
    assert list((target / "backups").glob("install_*/settings.json")), "the old settings.json should be backed up"


def test_install_moves_a_hook_registered_at_an_old_path(upgraded_install):
    """A hook registered at its old flat path is replaced by its current path, keeping other hooks."""
    current = f'bash "{upgraded_install}/hooks/ai_sdlc_workflow/hook_enforcement_plan_sections.sh"'
    assert plan_hook_commands(upgraded_install) == [current], "only the current path should be registered"
    assert OTHER_HOOK in pre_tool_use(upgraded_install), "an unrelated hook must be kept"


def project_install(tmp_path, **extra_env):
    """Install into a fresh repo folder with its own config directory, returning both and the result."""
    config, project = tmp_path / "config", tmp_path / "repo"
    config.mkdir(parents=True)
    project.mkdir(parents=True)
    result = run_install(config, answer="install", PROJECT=str(project), **extra_env)
    assert result.returncode == 0, f"a project install should succeed:\n{result.stdout}{result.stderr}"
    return config, project / ".claude"


@pytest.fixture(scope="module")
def default_project_install(tmp_path_factory):
    """Install once into a fresh repo folder, shared by the tests that only read a plain project install."""
    return project_install(tmp_path_factory.mktemp("default_project_install"), cwd=REPO_ROOT)


def test_project_install_writes_only_into_the_repo(default_project_install):
    """With PROJECT set, the config lands in the repo's .claude/ folder without preferences, and yours gets nothing."""
    config, target = default_project_install
    assert (target / "CLAUDE.md").is_file(), "CLAUDE.md should install into the repo's .claude/ folder"
    assert (target / "_rules_on_demand" / "01_standards" / "claude_config" / "guiding_principles.md").is_file(), (
        "on-demand files should too"
    )
    assert installed_files(config) == set(), "nothing but backups should land in your own config directory"
    assert preference_files(target) == set(), "a project install should have no preferences"


def test_project_install_points_rules_at_the_project_folder(default_project_install):
    """Every 'in your Claude config directory' pointer reads 'in this project's .claude/ folder' instead."""
    _, target = default_project_install
    texts = [path.read_text() for path in target.rglob("*.md")]
    assert not [text for text in texts if "in your Claude config directory" in text], "no pointer should name it"
    assert "in this project's `.claude/` folder" in (target / "CLAUDE.md").read_text(), "CLAUDE.md should name it"


def test_project_install_registers_only_the_hooks_asked_for(tmp_path, default_project_install):
    """A project install always registers the plan sections hook, the done checks hook only with HOOKS=1, and never a
    preference's hook."""
    plan = 'bash "$CLAUDE_PROJECT_DIR/.claude/hooks/ai_sdlc_workflow/hook_enforcement_plan_sections.sh"'
    _, target = default_project_install
    assert plan_hook_commands(target) == [plan], "the plan hook should be registered through CLAUDE_PROJECT_DIR"
    assert not (target / "hooks" / "ai_sdlc_workflow" / "hook_enforcement_done_checks.sh").exists(), (
        "no done checks hook by default"
    )
    assert not stop_hook_commands(target), "no done checks hook should be registered by default"

    _, target = project_install(tmp_path / "with", HOOKS="1")
    done = 'bash "$CLAUDE_PROJECT_DIR/.claude/hooks/ai_sdlc_workflow/hook_enforcement_done_checks.sh"'
    assert stop_hook_commands(target) == [done], "HOOKS=1 should register the done checks hook"
    assert preference_hook_commands(target) == [], "HOOKS=1 should register no preference's hook"
    assert preference_files(target) == set(), "HOOKS=1 should install no preference"


def test_project_install_backs_up_into_your_config_directory(tmp_path):
    """A file the project install overwrites is backed up in your config directory, never in the repo."""
    config, project = tmp_path / "config", tmp_path / "repo"
    (project / ".claude").mkdir(parents=True)
    config.mkdir()
    (project / ".claude" / "CLAUDE.md").write_text("the team's own notes\n")
    result = run_install(config, answer="install", PROJECT=str(project))
    assert result.returncode == 0, f"a project install should succeed:\n{result.stdout}{result.stderr}"
    backups = list((config / "backups").glob("project_repo_*/CLAUDE.md"))
    assert backups and backups[0].read_text() == "the team's own notes\n", "the old CLAUDE.md should be backed up"
    assert not (project / ".claude" / "backups").exists(), "no backup should be written inside the repo"


def test_a_project_that_isnt_a_folder_is_refused(tmp_path):
    """A PROJECT path that isn't a folder exits 1, says so and writes nothing."""
    result = run_install(tmp_path, answer="install", PROJECT=str(tmp_path / "missing"))
    assert result.returncode == 1, f"a missing project should be refused:\n{result.stdout}"
    assert "isn't a folder - nothing changed" in result.stderr, "the refusal should say why"
    assert not any(tmp_path.iterdir()), "nothing should be written"


def uninstall_project(config, project):
    """Uninstall from a project, failing the test if it doesn't succeed."""
    result = run_install(config, answer="uninstall", PROJECT=str(project), UNINSTALL="1")
    assert result.returncode == 0, f"a project uninstall should succeed:\n{result.stdout}{result.stderr}"


def test_project_uninstall_leaves_only_the_teams_files_and_settings(tmp_path):
    """A project uninstall removes what the install added and keeps the team's own files and settings."""
    config, target = project_install(tmp_path, HOOKS="1")
    (target / "team.md").write_text("ours\n")
    uninstall_project(config, target.parent)
    assert installed_files(target) == {"team.md", "settings.json"}, "only the team's files should remain"
    settings = json.loads((target / "settings.json").read_text())
    left = [entry for entries in settings["hooks"].values() for entry in entries]
    assert left == [] and settings["permissions"]["deny"] == [], "the config's hooks and deny rules should be removed"


def test_projects_with_the_same_name_each_get_their_own_files_back(tmp_path):
    """Uninstalling from two repos with the same folder name restores each one's own CLAUDE.md."""
    config = tmp_path / "config"
    config.mkdir()
    projects = [tmp_path / team / "app" for team in ("one", "two")]
    for project in projects:
        (project / ".claude").mkdir(parents=True)
        (project / ".claude" / "CLAUDE.md").write_text(f"{project.parent.name}\n")
        result = run_install(config, answer="install", PROJECT=str(project))
        assert result.returncode == 0, f"install should succeed:\n{result.stdout}{result.stderr}"
    for project in projects:
        uninstall_project(config, project)
    restored = [(project / ".claude" / "CLAUDE.md").read_text() for project in projects]
    assert restored == ["one\n", "two\n"], "each repo should get its own file back"


def test_project_uninstall_restores_a_backup_only_from_its_own_unhashed_folder(tmp_path):
    """A backup from before folders were hashed is used, but not one from a repo named as this one plus _2."""
    config, project = tmp_path / "config", tmp_path / "app"
    (project / ".claude").mkdir(parents=True)
    (project / ".claude" / "CLAUDE.md").write_text("installed\n")
    (project / ".claude" / ".playbook_install_manifest").write_text("CLAUDE.md\n")
    for folder, text in (("app_2026_01_01_000000", "mine\n"), ("app_2_2025_01_01_000000", "another repo's\n")):
        (config / "backups" / f"project_{folder}").mkdir(parents=True)
        (config / "backups" / f"project_{folder}" / "CLAUDE.md").write_text(text)
    uninstall_project(config, project)
    assert (project / ".claude" / "CLAUDE.md").read_text() == "mine\n", "only this repo's own backup should be restored"


def test_uninstall_removes_the_install_and_restores_what_it_replaced(tmp_path):
    """Uninstall removes installed files, restores the pre-install CLAUDE.md and strips only the config's settings."""
    (tmp_path / "CLAUDE.md").write_text("my old config\n")
    (tmp_path / "memory").mkdir()
    (tmp_path / "memory" / "note.md").write_text("keep me\n")
    (tmp_path / "settings.json").write_text(json.dumps({"model": "opus", "permissions": {"deny": ["Bash(rm:*)"]}}))
    assert run_install(tmp_path, answer="install").returncode == 0, "the install should succeed"

    result = run_install(tmp_path, answer="uninstall", UNINSTALL="1")

    assert result.returncode == 0, f"uninstall should succeed:\n{result.stdout}{result.stderr}"
    assert installed_files(tmp_path) == {"CLAUDE.md", "memory/note.md", "settings.json"}, "only the user's files stay"
    assert (tmp_path / "CLAUDE.md").read_text() == "my old config\n", "the replaced CLAUDE.md should be restored"
    settings = json.loads((tmp_path / "settings.json").read_text())
    assert settings["model"] == "opus" and settings["permissions"]["deny"] == ["Bash(rm:*)"], "user settings stay"
    assert plan_hook_commands(tmp_path) == [] and stop_hook_commands(tmp_path) == [], "the hooks should be removed"


def commit_config(repo, env, files):
    """Write config files under src/claude/ in a test repo and commit them, as a playbook release would."""
    for path, text in files.items():
        (repo / "src" / "claude" / path).parent.mkdir(parents=True, exist_ok=True)
        (repo / "src" / "claude" / path).write_text(text)
    subprocess.run(["git", "add", "src/claude"], cwd=repo, env=env, check=True)
    subprocess.run(["git", "commit", "-q", "-m", "release"], cwd=repo, env=env, check=True)


# an always-on rule and an on-demand one, which installs to _rules_on_demand/, each with a
# pointer a project install rewrites
RULES = {
    "rules/always_on/rule.md": "rule {}: see it in your Claude config directory\n",
    "rules/on_demand/detail.md": "detail {}: see it in your Claude config directory\n",
}
INSTALLED = ["rules/always_on/rule.md", "_rules_on_demand/detail.md"]


def release(version):
    """Return the rule files as a given playbook release has them."""
    return {path: text.format(version) for path, text in RULES.items()}


def test_an_upgrade_backs_up_the_installs_own_copies_where_uninstall_wont_restore_them(tmp_path):
    """An upgrade backs up the previous install's copies, even edited ones, to an upgrade folder uninstall skips."""
    repo, config = tmp_path / "repo", tmp_path / "config"
    repo.mkdir()
    config.mkdir()
    env = isolated_git_repo(repo)
    commit_config(repo, env, release(1))
    assert run_install(config, answer="install", cwd=repo).returncode == 0, "the first install should work"
    (config / INSTALLED[0]).write_text("the user's edit of the installed rule\n")
    commit_config(repo, env, release(2))
    assert run_install(config, answer="install", cwd=repo).returncode == 0, "the upgrade should work"
    assert list((config / "backups").glob(f"install_upgrade_*/{INSTALLED[0]}")), "the edited copy goes to upgrade_"

    result = run_install(config, answer="uninstall", cwd=repo, UNINSTALL="1")

    assert result.returncode == 0, f"uninstall should succeed:\n{result.stdout}{result.stderr}"
    for installed in INSTALLED:
        assert not (config / installed).exists(), f"no copy of {installed} should be restored"


def test_a_tracked_file_missing_from_the_working_tree_counts_as_removed(tmp_path):
    """A file deleted from the checkout but still tracked is removed from the install, rather than emptied."""
    repo, config = tmp_path / "repo", tmp_path / "config"
    repo.mkdir()
    commit_config(repo, isolated_git_repo(repo), release(1))
    assert run_install(config, answer="install", cwd=repo).returncode == 0, "the first install should work"
    (repo / "src" / "claude" / "rules" / "always_on" / "rule.md").unlink()

    result = run_install(config, answer="install", cwd=repo)

    assert result.returncode == 0, f"install should succeed:\n{result.stdout}{result.stderr}"
    assert not (config / INSTALLED[0]).exists(), "the deleted file should be removed"
    assert (config / INSTALLED[1]).is_file(), "the other file should stay"


def test_uninstall_restores_the_oldest_backup(tmp_path):
    """When several backups hold a file, uninstall restores the oldest, and never an upgrade's or uninstall's."""
    (tmp_path / "CLAUDE.md").write_text("installed\n")
    (tmp_path / ".playbook_install_manifest").write_text("CLAUDE.md\n")
    stamps = ("2025_01_01_000000", "2026_01_01_000000", "upgrade_2024_01_01_000000", "uninstall_2024_01_01_000000")
    for stamp in stamps:
        (tmp_path / "backups" / f"install_{stamp}").mkdir(parents=True)
        (tmp_path / "backups" / f"install_{stamp}" / "CLAUDE.md").write_text(stamp)

    result = run_install(tmp_path, answer="uninstall", UNINSTALL="1")

    assert result.returncode == 0, f"uninstall should succeed:\n{result.stdout}{result.stderr}"
    assert (tmp_path / "CLAUDE.md").read_text() == "2025_01_01_000000", "the oldest install backup should be restored"


def test_an_install_prunes_old_backups_but_uninstall_still_restores_the_users_file(tmp_path):
    """Install says it deletes older backups, then does, but keeps the one holding the user's own file."""
    backups = tmp_path / "backups"
    (backups / "install_2025_01_01_000000").mkdir(parents=True)
    (backups / "install_2025_01_01_000000" / "CLAUDE.md").write_text("my own config\n")
    for day in range(1, 8):
        (backups / f"install_2026_01_0{day}_000000").mkdir()
        (backups / f"install_2026_01_0{day}_000000" / "settings.json").write_text("{}\n")
    (tmp_path / "CLAUDE.md").write_text("an earlier version\n")
    (tmp_path / ".playbook_install_manifest").write_text("CLAUDE.md\n")

    cancelled = run_install(tmp_path, answer="no")
    assert "keeping the newest 5" in cancelled.stdout, "the deletion should be named before you confirm"
    assert len(list(backups.iterdir())) == 8, "cancelling should delete nothing"

    assert run_install(tmp_path, answer="install").returncode == 0, "the install should work"
    assert not (backups / "install_2026_01_02_000000").exists(), "an older settings backup should be deleted"

    assert run_install(tmp_path, answer="uninstall", UNINSTALL="1").returncode == 0, "the uninstall should work"
    assert (tmp_path / "CLAUDE.md").read_text() == "my own config\n", "the user's file should be restored"


def test_a_wrong_answer_cancels_uninstall(tmp_path):
    """Typing anything other than 'uninstall' cancels with exit 1 and changes nothing."""
    (tmp_path / "CLAUDE.md").write_text("installed\n")
    (tmp_path / ".playbook_install_manifest").write_text("CLAUDE.md\n")

    result = run_install(tmp_path, answer="install", UNINSTALL="1")

    assert result.returncode == 1, f"a wrong answer should cancel:\n{result.stdout}"
    assert "nothing changed" in result.stdout, "the cancellation should be reported"
    assert installed_files(tmp_path) == {"CLAUDE.md", ".playbook_install_manifest"}, "nothing should change"


def test_uninstall_without_a_terminal_changes_nothing(tmp_path):
    """With no terminal attached, uninstall exits 1, says how to run it yourself and leaves the install in place."""
    (tmp_path / "CLAUDE.md").write_text("installed\n")
    (tmp_path / ".playbook_install_manifest").write_text("CLAUDE.md\n")

    result = run_install(tmp_path, UNINSTALL="1")

    assert result.returncode == 1, f"uninstall should refuse without a terminal:\n{result.stdout}"
    assert "Run make uninstall from your own terminal" in result.stdout, "the refusal should name the make target"
    unchanged = {"CLAUDE.md", ".playbook_install_manifest"}
    assert installed_files(tmp_path) == unchanged, "nothing should change without a terminal"


def test_uninstall_with_no_manifest_removes_nothing(tmp_path):
    """Without an install manifest, uninstall says there's nothing to remove and leaves files alone."""
    (tmp_path / "CLAUDE.md").write_text("my own config\n")

    result = run_install(tmp_path, answer="uninstall", UNINSTALL="1")

    assert result.returncode == 1, f"uninstall should stop:\n{result.stdout}"
    assert "nothing to uninstall" in result.stdout, "it should say there's nothing to uninstall"
    assert (tmp_path / "CLAUDE.md").read_text() == "my own config\n", "the user's file must be untouched"


def test_yes_installs_without_a_terminal(tmp_path, monkeypatch):
    """Outside Claude Code, YES=1 installs with no terminal and no typed answer."""
    monkeypatch.delenv("CLAUDECODE", raising=False)

    result = run_install(tmp_path, YES="1")

    assert result.returncode == 0, f"YES=1 should install without a terminal:\n{result.stdout}{result.stderr}"
    assert (tmp_path / "CLAUDE.md").is_file(), "the config should be installed"


def test_yes_is_refused_inside_claude_code(tmp_path):
    """With CLAUDECODE set, as in Claude's Bash tool, YES=1 exits 1 and writes nothing."""
    result = run_install(tmp_path, YES="1", CLAUDECODE="1")

    assert result.returncode == 1, f"YES=1 should be refused inside Claude Code:\n{result.stdout}"
    assert "can't be used from Claude Code" in result.stdout, "the refusal should say why"
    assert not any(tmp_path.iterdir()), "nothing should be written"


def test_authoring_templates_and_readmes_never_install(full_install):
    """Authoring templates and READMEs, which explain folders to people browsing, stay in the repo, while templates
    that rules point to still install."""
    installed = installed_files(full_install)
    assert not {path for path in installed if path in AUTHORING_TEMPLATES or path.startswith("_templates/skills/")}
    assert "_templates/preferences/TODO.md.template" in installed, "the TODO template a preference points to installs"
    for readme in ("README.md", "hooks/README.md", "rules/always_on/README.md"):
        assert (SOURCE / readme).is_file(), f"the repo should have {readme}"
    readmes = [path for path in installed if path.endswith("README.md")]
    assert readmes == [], f"no README should install: {readmes}"


def preference_files(target):
    """Return the installed files that are preferences."""
    return {path for path in installed_files(target) if is_preference(path)}


@pytest.mark.parametrize(
    ("project", "value", "reason"), [(False, "yes", "can only be 1 or 0"), (True, "1", "don't install into a project")]
)
def test_a_preferences_value_that_cant_apply_is_refused(tmp_path, project, value, reason):
    """PREFERENCES can only be 1 or 0, and never 1 in a project, and a refused install changes nothing."""
    config, repo = tmp_path / "config", tmp_path / "repo"
    repo.mkdir()
    refused = run_install(config, answer="install", PREFERENCES=value, **({"PROJECT": str(repo)} if project else {}))

    assert refused.returncode == 1, f"PREFERENCES={value} should be refused:\n{refused.stdout}"
    assert reason in refused.stdout, "it should say why"
    assert not config.exists() and not any(repo.iterdir()), "a refused install should change nothing"


def test_a_first_install_of_the_whole_config_has_no_preferences(tmp_path):
    """A plain first install adds the standards and the plan sections hook, but no preference or preference's hook."""
    result = run_install(tmp_path, answer="install", cwd=REPO_ROOT)
    assert result.returncode == 0, f"install should succeed:\n{result.stdout}{result.stderr}"
    assert installed_files(tmp_path) - BOOKKEEPING == {installed_path(path) for path in tracked_config_files()}
    assert preference_files(tmp_path) == set(), "a first install should have no preferences"
    assert preference_hook_commands(tmp_path) == [] and len(plan_hook_commands(tmp_path)) == 1
    assert "PREFERENCES=1" in result.stdout, "it should say how to add them"


# the skills became preferences later, so an older install without preferences may still list them
@pytest.mark.parametrize(
    ("listed", "kept"), [(OUTPUT_FORMAT, True), ("skills/claude-kaizen/SKILL.md", False)], ids=["with", "without"]
)
def test_a_plain_install_over_an_older_one_keeps_its_choice(tmp_path, listed, kept):
    """An install from before preferences were opt-in keeps them if it had them, and isn't opted in by a skill."""
    (tmp_path / listed).parent.mkdir(parents=True)
    (tmp_path / listed).write_text("from an earlier install\n")
    (tmp_path / ".playbook_install_manifest").write_text(f"{listed}\n")
    result = run_install(tmp_path, answer="install")
    assert result.returncode == 0, f"install should succeed:\n{result.stdout}{result.stderr}"
    assert (tmp_path / OUTPUT_FORMAT).exists() is kept, "the earlier choice should be kept"
    assert len(preference_hook_commands(tmp_path)) == (2 if kept else 0), "the hooks should follow the choice"


def test_the_preferences_choice_is_remembered_until_changed_or_uninstalled(tmp_path):
    """Plain installs repeat the last choice, and uninstall leaves only the user's files, so the next starts afresh."""
    config = tmp_path / "config"
    config.mkdir()
    (config / "CLAUDE.md").write_text("my old config\n")
    for flag, expected in (("", False), ("1", True), ("", True), ("0", False), ("", False), ("1", True)):
        result = run_install(config, answer="install", **({"PREFERENCES": flag} if flag else {}))
        assert result.returncode == 0, f"install with PREFERENCES={flag!r} should work:\n{result.stdout}"
        assert (config / OUTPUT_FORMAT).exists() is expected, f"wrong preferences after PREFERENCES={flag!r}"
        assert len(preference_hook_commands(config)) == (2 if expected else 0), "the hooks should follow the choice"
        if not expected:
            assert preference_files(config) == set(), "every preference should be left out"
            assert not (config / "rules" / "always_on" / "02_preferences").exists(), "no empty folder should be left"

    result = run_install(config, answer="uninstall", UNINSTALL="1")

    assert result.returncode == 0, f"uninstall should succeed:\n{result.stdout}{result.stderr}"
    assert installed_files(config) - {"settings.json"} == {"CLAUDE.md"}, "only the user's own files should remain"
    assert (config / "CLAUDE.md").read_text() == "my old config\n", "the user's CLAUDE.md should be restored"
    assert run_install(config, answer="install").returncode == 0, "the next install should work"
    assert preference_files(config) == set(), "an install after an uninstall should start afresh"


def seed_plans(tmp_path):
    """Save a finished plan in 02_active/ and an old scratch plan, returning (home, config, plan, scratch plan)."""
    home, config = tmp_path / "home", tmp_path / "config"
    plan = config / "_plans" / "02_active" / "x"
    plan.mkdir(parents=True)
    (plan / "plan.md").write_text("# Plan\n\n**Plan Status:** ✅ Done · updated 2026-01-01\n", encoding="utf-8")
    scratch = config / "plans" / "x.md"
    scratch.parent.mkdir(parents=True)
    scratch.write_text("scratch\n")
    os.utime(scratch, (0, 0))
    return home, config, plan, scratch


def test_a_global_install_files_plans(tmp_path):
    """An install with preferences says it files plans, then files saved plans and archives old scratch plans."""
    home, config, plan, scratch = seed_plans(tmp_path)
    result = run_install(config, answer="install", HOME=str(home), PREFERENCES="1")
    assert result.returncode == 0, f"install should succeed:\n{result.stdout}{result.stderr}"
    assert "files saved plans" in result.stdout, "the confirmation should mention filing"
    assert not plan.exists() and (config / "_plans" / "04_done" / "x" / "plan.md").is_file()
    assert not scratch.exists() and (config / "plans" / "archive" / "x.md").is_file()


@pytest.mark.parametrize("skip", ["PROJECT", "PREFERENCES", "UNINSTALL", "cancelled"])
def test_other_runs_leave_plans_alone(tmp_path, skip):
    """A project install, PREFERENCES=0, an uninstall and a cancelled install file nothing."""
    home, config, plan, scratch = seed_plans(tmp_path)
    (tmp_path / "project").mkdir()
    answer, code, extra_env = {
        "PROJECT": ("install", 0, {"PROJECT": str(tmp_path / "project")}),
        "PREFERENCES": ("install", 0, {"PREFERENCES": "0"}),
        "UNINSTALL": ("uninstall", 0, {"UNINSTALL": "1"}),
        "cancelled": ("no", 1, {"PREFERENCES": "1"}),
    }[skip]
    if skip == "UNINSTALL":
        # a manifest and one installed file give the uninstall something to remove
        (config / "CLAUDE.md").write_text("installed\n")
        (config / ".playbook_install_manifest").write_text("CLAUDE.md\n")
    result = run_install(config, answer=answer, HOME=str(home), **extra_env)
    assert result.returncode == code, f"unexpected exit:\n{result.stdout}{result.stderr}"
    assert plan.exists() and scratch.exists(), "no plan should move"
    assert ("files saved plans" in result.stdout) is (skip == "cancelled"), "only a filing install should mention it"


@pytest.mark.parametrize("exit_code", [1, 127])
def test_a_filing_failure_only_warns(tmp_path, exit_code):
    """A script error, or the 127 a shell gives for a missing python3, warns, and the install still succeeds."""
    home, config, plan, _ = seed_plans(tmp_path)
    python = tmp_path / "bin" / "python3"
    python.parent.mkdir()
    write_stub(python, f"#!/bin/sh\nexit {exit_code}\n")
    path = f"{python.parent}{os.pathsep}{os.environ['PATH']}"
    result = run_install(config, answer="install", HOME=str(home), PATH=path, PREFERENCES="1")
    assert result.returncode == 0, f"install should still succeed:\n{result.stdout}{result.stderr}"
    assert "plans weren't filed" in result.stdout, "the failure should be reported"
    assert (config / "CLAUDE.md").is_file() and plan.exists()
