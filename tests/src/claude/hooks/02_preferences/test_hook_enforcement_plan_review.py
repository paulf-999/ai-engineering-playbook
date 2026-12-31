"""Tests for the plan review hook, which blocks a long plan its cold reviewer scores too low, for two rounds."""

import json
import os
import shutil
import subprocess

import pytest
from _paths import REPO_ROOT
from _plan_hook_input import exit_plan_input, steps

HOOK = REPO_ROOT / "src" / "claude" / "hooks" / "02_preferences" / "hook_enforcement_plan_review.sh"
RULES = REPO_ROOT / "src" / "claude" / "rules"
WORKFLOW_RULE = RULES / "always_on" / "01_standards" / "ai_sdlc_workflow.md"
SAVING_RULE = RULES / "on_demand" / "02_preferences" / "claude_saved_plans.md"
MIN_PLAN_LINES = 30
INTENT_SECTIONS = (
    "Problem",
    "Proposed Outcome",
    "Success",
    "Constraints",
    "Open Questions",
)
# a plan long enough to review, with the Intent and Spec headings the sections hook requires
LONG_PLAN = "## 1. Intent\n\nWhy.\n\n## 2. Spec\n\nWhat.\n\n## 3. Plan\n\n" + steps(MIN_PLAN_LINES)
ALL_TENS = {"intent": 10, "spec": 10, "plan": 10, "writing_style": 10, "decisions": 10}
# a verdict with no decisions score
NO_DECISIONS = {"scores": {theme: 10 for theme in ALL_TENS if theme != "decisions"}, "findings": []}
# a stub claude that saves its prompt, then prints the reply file and exits with STUB_EXIT
STUB_CLAUDE = """#!/bin/bash
cat > "${STUB_DIR}/prompt.txt"
cat "${STUB_DIR}/reply.json" 2> /dev/null
exit "${STUB_EXIT:-0}"
"""
# a stub perl that saves the seconds the hook gives the reviewer, then runs the real perl
STUB_PERL = """#!/bin/bash
echo "$3" > "${STUB_DIR}/limit.txt"
exec "${REAL_PERL}" "$@"
"""


def _make_transcript(tmp_path, session="s1"):
    """Write a session transcript holding the user's words in each form Claude Code saves them, and others' words."""
    human = {"origin": {"kind": "human"}}
    option = {"label": "Postgres", "description": "Runs on our own server."}
    answer = {
        "questions": [{"question": "Which database?", "options": [option, {"label": "MySQL", "description": "No."}]}],
        "answers": {"Which database?": "Postgres"},
        "annotations": {"Which database?": {"notes": "version 17 only"}},
    }
    rejection = (
        "The user doesn't want to proceed with this tool use. To tell you how to proceed, the user said:\nuse one PR"
    )

    def said(text):
        return {"type": "assistant", "message": {"content": [{"type": "text", "text": text}]}}

    def result(text, **fields):
        return {"type": "user", "message": {"content": [{"type": "tool_result", "content": text, **fields}]}}

    rows = [
        {"type": "user", "message": {"content": "add a login page"}, **human},
        said("Shall I also add rate limiting?"),
        {"type": "assistant", "message": {"content": [{"type": "tool_use", "name": "Read", "input": {}}]}},
        {"type": "user", "message": {"content": [{"type": "text", "text": "yes to that"}]}, **human},
        result("Your questions have been answered: Postgres") | {"toolUseResult": answer},
        result(rejection, is_error=True),
        {"type": "attachment", "attachment": {"type": "queued_command", "prompt": "skip the logo", **human}},
        {"type": "user", "message": {"content": "an agent's report"}, "origin": {"kind": "peer"}},
        {"type": "user", "message": {"content": "a reminder"}, "isMeta": True},
        result("a file's text"),
        {"type": "user", "message": {"content": "Implement the plan"}, "planContent": "Decisions: keep the old API"},
        {"type": "user", "message": {"content": "a subagent's brief"}, "isSidechain": True, **human},
        {"type": "user", "message": {"content": "first " + "x" * 9000 + " and drop the footer"}, **human},
    ]
    lines = [json.dumps(row) for row in rows]
    # Claude Code may still be writing the last line
    (tmp_path / f"{session}.jsonl").write_text("\n".join([*lines, '{"type": "us']))


def _make_stub(tmp_path):
    """Put a stub claude first on PATH, with a memory folder beside the transcript, and return a hook runner."""
    (tmp_path / "bin").mkdir()
    (tmp_path / "memory").mkdir()
    claude = tmp_path / "bin" / "claude"
    claude.write_text(STUB_CLAUDE)
    claude.chmod(0o755)

    def run(plan, verdict=None, raw=None, stub_exit=0, session="s1"):
        """Run the hook on plan, with the stub replying verdict as claude -p JSON, or raw text if given."""
        reply = raw if raw is not None else json.dumps({"result": json.dumps(verdict), "is_error": False})
        (tmp_path / "reply.json").write_text(reply)
        transcript = str(tmp_path / f"{session}.jsonl")
        payload = json.loads(exit_plan_input(plan)) | {"session_id": session, "transcript_path": transcript}
        env = os.environ | {
            "PATH": f"{tmp_path / 'bin'}:{os.environ['PATH']}",
            "REAL_PERL": shutil.which("perl"),
            "STUB_DIR": str(tmp_path),
            "STUB_EXIT": str(stub_exit),
            "TMPDIR": str(tmp_path),
        }
        return subprocess.run(
            ["bash", str(HOOK)],
            input=json.dumps(payload),
            env=env,
            capture_output=True,
            text=True,
            check=False,
            timeout=60,
        )

    run.prompt = tmp_path / "prompt.txt"
    run.log = tmp_path / "memory" / "plan_reviews.log"
    return run


def context(result):
    """Return the additionalContext the hook printed for Claude on stdout."""
    return json.loads(result.stdout)["hookSpecificOutput"]["additionalContext"]


def user_message(result):
    """Return the systemMessage the hook printed for the user on a denied plan."""
    assert denied(result), f"the plan should be denied:\n{result.stdout}"
    return json.loads(result.stdout)["systemMessage"]


def dialog_message(result, plan=LONG_PLAN):
    """Return the reason shown in the approval dialog, checking the output Claude Code needs in order to show it."""
    assert result.returncode == 0, f"the hook should exit 0:\n{result.stderr}"
    output = json.loads(result.stdout)["hookSpecificOutput"]
    assert output["permissionDecision"] == "ask", "the user's approval should still be asked for"
    assert output["updatedInput"] == json.loads(exit_plan_input(plan))["tool_input"], "the plan should be unchanged"
    return output["permissionDecisionReason"]


def denied(result):
    """Return whether the hook denied the plan."""
    assert result.returncode == 0, f"the hook should exit 0:\n{result.stderr}"
    return json.loads(result.stdout).get("hookSpecificOutput", {}).get("permissionDecision") == "deny"


def deny_reason(result):
    """Return the reason the hook gave Claude for denying the plan."""
    assert denied(result), f"the plan should be denied:\n{result.stdout}"
    return json.loads(result.stdout)["hookSpecificOutput"]["permissionDecisionReason"]


@pytest.mark.parametrize(
    "plan",
    [
        "## Intent\n\nWhy.\n\n## Spec\n\nWhat.\n" + steps(MIN_PLAN_LINES - 5),
        "# Plan\n\nNo sections here.\n" + steps(MIN_PLAN_LINES),
    ],
)
def test_a_short_plan_or_one_without_sections_is_not_reviewed(tmp_path, plan):
    """A plan one line short of 30, or one the sections hook already blocks, exits 0 without calling claude."""
    stub = _make_stub(tmp_path)
    result = stub(plan, {"scores": ALL_TENS, "findings": []})
    assert result.returncode == 0 and result.stdout == "", f"the plan should pass silently:\n{result.stderr}"
    assert not stub.prompt.exists(), "claude should not be called"
    assert not stub.log.exists(), "a plan that isn't reviewed should not be logged"


def test_a_plan_of_exactly_30_lines_is_reviewed(tmp_path):
    """The shortest plan that counts as long, headings included, goes to the reviewer."""
    stub = _make_stub(tmp_path)
    plan = "## Intent\n\nWhy.\n\n## Spec\n\nWhat.\n" + steps(MIN_PLAN_LINES - 4)
    stub(plan, {"scores": ALL_TENS, "findings": []})
    assert stub.prompt.exists(), "claude should be called"


def test_a_plan_scored_10_on_every_theme_is_allowed(tmp_path):
    """An all-10 verdict allows the plan and tells the user its scores, and the reviewer saw the plan and style rule."""
    stub = _make_stub(tmp_path)
    result = stub(LONG_PLAN, {"scores": ALL_TENS, "findings": []})
    assert not denied(result), f"the plan should be allowed:\n{result.stdout}"
    assert "passed" in dialog_message(result) and "intent 10/10" in dialog_message(result)
    assert "Plan review scores: intent 10/10" in context(result), "the saving rule finds the scores by this text"
    prompt = stub.prompt.read_text()
    assert LONG_PLAN.strip() in prompt, "the reviewer should see the plan"
    assert "British Spelling" in prompt, "the reviewer should see the writing style rule"


def test_a_plan_at_the_bar_passes_and_shows_its_findings(tmp_path):
    """Scores of 8 with decisions at 10 allow the plan, and the user and Claude both get the scores and findings."""
    stub = _make_stub(tmp_path)
    scores = {theme: 8 for theme in ALL_TENS} | {"decisions": 10}
    result = stub(LONG_PLAN, {"scores": scores, "findings": ["plan: step 3 has no check."]})
    assert "passed" in dialog_message(result) and "plan 8/10" in dialog_message(result)
    assert "- plan: step 3 has no check." in dialog_message(result), "the user should see the lower finding"
    assert "plan 8/10" in context(result), "Claude needs the scores to save them with the plan"
    assert "- plan: step 3 has no check." in context(result), "Claude needs the findings to save them too"


def test_a_plan_weak_only_on_writing_style_passes_and_shows_its_findings(tmp_path):
    """A writing style score of 5 with every other theme at 10 allows the plan, and the dialog lists the findings."""
    stub = _make_stub(tmp_path)
    verdict = {"scores": ALL_TENS | {"writing_style": 5}, "findings": ["writing_style: the Change bullet is too long."]}
    message = dialog_message(stub(LONG_PLAN, verdict))
    assert "passed" in message and "writing_style 5/10" in message
    assert "- writing_style: the Change bullet is too long." in message, "the user should see the style finding"


def test_a_plan_scored_under_8_is_blocked_with_the_findings(tmp_path):
    """Any theme but writing style under 8 denies the plan with its findings, and tells the user the round."""
    stub = _make_stub(tmp_path)
    verdict = {"scores": ALL_TENS | {"spec": 7}, "findings": ["Spec has no Out of Scope bullet."]}
    result = stub(LONG_PLAN, verdict)
    assert "spec 7/10" in deny_reason(result), "the reason should give the scores"
    assert "Spec has no Out of Scope bullet." in deny_reason(result), "the reason should list the findings"
    assert "spec 7/10" in user_message(result) and "round 1 of 2" in user_message(result)


def test_a_decisions_score_under_10_is_blocked_and_sent_to_the_user(tmp_path):
    """A decisions score under 10 denies the plan, and tells Claude to ask the user about those findings."""
    stub = _make_stub(tmp_path)
    verdict = {"scores": ALL_TENS | {"decisions": 9}, "findings": ["decisions: the database choice isn't agreed."]}
    result = stub(LONG_PLAN, verdict)
    assert "decisions 9/10" in deny_reason(result), "the reason should give the score"
    assert "ask the user" in deny_reason(result).lower(), "the reason should send Claude to the user"


def test_the_reviewer_checks_agreed_decisions_against_what_the_user_said(tmp_path):
    """The reviewer sees the user's messages, answers and feedback, with what Claude had asked, and nobody else's."""
    stub = _make_stub(tmp_path)
    _make_transcript(tmp_path)
    stub(LONG_PLAN, {"scores": ALL_TENS, "findings": []})
    prompt = stub.prompt.read_text()
    conversation = prompt.split(LONG_PLAN.strip())[1]
    messages = ("add a login page", "yes to that", "use one PR", "skip the logo", "first x", "and drop the footer")
    for words in (*messages, "Which database?", "Postgres", "version 17 only", "keep the old API"):
        assert words in conversation, f"the reviewer should see {words!r}"
    assert "Shall I also add rate limiting?" in conversation, "a yes means nothing without the question"
    assert "Runs on our own server." in conversation, "a chosen option should come with its description"
    for words in ("an agent's report", "a reminder", "a file's text", "a subagent's brief", "MySQL"):
        assert words not in conversation, f"{words!r} isn't something the user said or chose"
    assert "take the listed decisions as agreed" not in prompt, "the reviewer should check the decisions"


def test_a_long_conversation_keeps_its_latest_part(tmp_path):
    """The reviewer sees only the end of a long conversation, and is told that earlier messages are missing."""
    stub = _make_stub(tmp_path)
    rows = [
        {"type": "user", "origin": {"kind": "human"}, "message": {"content": f"m{n} " + "x" * 3000}} for n in range(60)
    ]
    (tmp_path / "s1.jsonl").write_text("\n".join(json.dumps(row) for row in rows))
    stub(LONG_PLAN, {"scores": ALL_TENS, "findings": []})
    prompt = stub.prompt.read_text()
    assert "m59 " in prompt and "m0 " not in prompt, "only the latest messages should be kept"
    assert "earlier messages are left out" in prompt, "the reviewer should know some are missing"


def test_with_no_conversation_to_read_the_user_hears_the_decisions_werent_checked(tmp_path):
    """With no transcript, the reviewer trusts the plan's list, and the dialog says so on a pass or a cap."""
    stub = _make_stub(tmp_path)
    clean = {"scores": ALL_TENS, "findings": []}
    weak = {"scores": ALL_TENS | {"plan": 7}, "findings": ["Step 3 has no check."]}
    assert "weren't checked" in dialog_message(stub(LONG_PLAN, clean)), "a pass shouldn't hide the missing check"
    assert "take the listed decisions as agreed" in stub.prompt.read_text()
    capped = [stub(LONG_PLAN, weak) for _ in range(3)][-1]
    assert "weren't checked" in dialog_message(capped), "a capped plan should say so too"
    _make_transcript(tmp_path)
    assert "weren't checked" not in dialog_message(stub(LONG_PLAN, clean)), "the decisions were checked this time"


def test_findings_nested_in_the_scores_are_read_as_findings(tmp_path):
    """A reply with findings inside scores passes when every theme is 10, and otherwise lists them as findings."""
    stub = _make_stub(tmp_path)
    result = stub(LONG_PLAN, {"scores": ALL_TENS | {"findings": []}})
    assert not denied(result), f"an all-10 plan should be allowed:\n{result.stdout}"
    result = stub(LONG_PLAN, {"scores": ALL_TENS | {"spec": 7, "findings": ["spec: no Out of Scope bullet."]}})
    assert "\n- spec: no Out of Scope bullet." in deny_reason(result), "the findings should be listed"


def test_the_third_submission_passes_with_the_findings_for_the_user(tmp_path):
    """After two blocks, the next submission passes with the findings for Claude and the user."""
    stub = _make_stub(tmp_path)
    verdict = {"scores": ALL_TENS | {"plan": 7}, "findings": ["Step 3 has no check."]}
    assert all(denied(stub(LONG_PLAN, verdict)) for _ in range(2)), "the first two submissions should be denied"
    result = stub(LONG_PLAN, verdict)
    assert not denied(result), f"the third submission should pass:\n{result.stdout}"
    assert "Step 3 has no check." in context(result), "the findings should reach Claude"
    assert "plan 7/10" in dialog_message(result) and "after 2 rounds" in dialog_message(result)
    assert "Step 3 has no check." in dialog_message(result), "the findings should reach the user"
    assert denied(stub(LONG_PLAN, verdict, session="s2")), "another session gets its own rounds"


@pytest.mark.parametrize("ending", ["passed", "capped"])
def test_the_next_plan_in_a_session_gets_its_own_two_rounds(tmp_path, ending):
    """Once a plan passes or is capped, the next plan in the session is denied twice before it goes through."""
    stub = _make_stub(tmp_path)
    weak = {"scores": ALL_TENS | {"plan": 7}, "findings": ["Step 3 has no check."]}
    clean = {"scores": ALL_TENS, "findings": []}
    first_plan = [weak, weak, clean if ending == "passed" else weak]
    assert [denied(stub(LONG_PLAN, verdict)) for verdict in first_plan] == [True, True, False]
    second_plan = [denied(stub(LONG_PLAN, weak)) for _ in range(3)]
    assert second_plan == [True, True, False], f"the second plan should get two rounds: {second_plan}"


def test_the_reviewer_is_given_60_seconds(tmp_path):
    """The hook limits the reviewer to 60 seconds."""
    stub = _make_stub(tmp_path)
    perl = tmp_path / "bin" / "perl"
    perl.write_text(STUB_PERL)
    perl.chmod(0o755)
    stub(LONG_PLAN, {"scores": ALL_TENS, "findings": []})
    assert (tmp_path / "limit.txt").read_text().strip() == "60"


@pytest.mark.parametrize(
    ("raw", "stub_exit"),
    [
        ("", 1),
        ("not json", 0),
        (json.dumps({"result": "no verdict"}), 0),
        (json.dumps({"result": json.dumps(NO_DECISIONS)}), 0),
    ],
)
def test_a_failed_review_lets_the_plan_through_with_a_note(tmp_path, raw, stub_exit):
    """When claude fails or returns no verdict, the hook exits 0 and notes that the plan wasn't reviewed."""
    stub = _make_stub(tmp_path)
    result = stub(LONG_PLAN, raw=raw, stub_exit=stub_exit)
    assert result.returncode == 0, f"a failed review should not block:\n{result.stderr}"
    assert "wasn't reviewed" in context(result), "Claude should hear the review didn't run"
    assert "wasn't reviewed" in dialog_message(result), "the user should hear the review didn't run"


def test_each_review_outcome_is_logged_with_its_scores(tmp_path):
    """Each reviewed plan adds one line to plan_reviews.log in the memory folder, giving its outcome and scores."""
    stub = _make_stub(tmp_path)
    weak = {"scores": ALL_TENS | {"plan": 7}, "findings": ["Step 3 has no check."]}
    for verdict in (weak, weak, weak):
        stub(LONG_PLAN, verdict)
    stub(LONG_PLAN, {"scores": ALL_TENS, "findings": []}, session="s2")
    stub(LONG_PLAN, raw="not json", session="s3")
    lines = stub.log.read_text().splitlines()
    outcomes = [line.split(" outcome=")[1].split()[0] for line in lines]
    assert outcomes == ["blocked", "blocked", "capped", "passed", "unreviewed"], f"unexpected log:\n{lines}"
    assert "session=s1" in lines[0] and "plan=7" in lines[0], f"a line should give its session and scores:\n{lines[0]}"


def test_the_hook_prompt_and_both_rules_name_the_five_intent_sections(tmp_path):
    """The reviewer's intent criterion, the workflow rule and the saving template name the same sections."""
    stub = _make_stub(tmp_path)
    stub(LONG_PLAN, {"scores": ALL_TENS, "findings": []})
    criterion = stub.prompt.read_text().split("- intent:")[1].split("- spec:")[0]
    # the prompt wraps its lines, so a section's name can span two of them
    criterion = " ".join(criterion.split())
    row = next(line for line in WORKFLOW_RULE.read_text().splitlines() if line.startswith("| `1. Intent`"))
    template = SAVING_RULE.read_text().split("```markdown")[1].split("```")[0]
    # the saved file lists the Success checks under their own heading, below the table
    saved_names = {"Problem": "**Problem 1**", "Success": "\n## How We'll Know It's Fixed\n"}
    for section in INTENT_SECTIONS:
        assert section in criterion, f"the hook's intent criterion should name {section}"
        assert f"**{section}**" in row, f"the workflow rule's Intent row should name {section}"
        saved_name = saved_names.get(section, f"**{section}**")
        assert saved_name in template, f"the saving rule's template should have a place for {section}"


def test_the_hook_prompt_and_the_workflow_rule_state_the_same_bullet_limits(tmp_path):
    """The reviewer's writing_style criterion checks the length and count limits the workflow rule sets."""
    stub = _make_stub(tmp_path)
    stub(LONG_PLAN, {"scores": ALL_TENS, "findings": []})
    criterion = stub.prompt.read_text().split("- writing_style:")[1].split("- decisions:")[0]
    criterion = " ".join(criterion.split())
    rule = next(line for line in WORKFLOW_RULE.read_text().splitlines() if "**Bullet Limits:**" in line)
    for limit in ("100 characters", "bullet's children", "5 bullets"):
        assert limit in rule, f"the workflow rule's Bullet Limits should state {limit}"
        assert limit in criterion, f"the hook's writing_style criterion should check {limit}"


def test_the_hook_prompt_and_the_saving_rule_both_ask_for_files_that_stand_alone(tmp_path):
    """One breach of the saving rule's Stands Alone bullets passes, unless it's a Success that proves too little."""
    stub = _make_stub(tmp_path)
    stub(LONG_PLAN, {"scores": ALL_TENS, "findings": []})
    criterion = stub.prompt.read_text().split("- stands alone:")[-1].split("Judge the plan text alone.")[0]
    criterion = " ".join(criterion.split())
    rule = SAVING_RULE.read_text().split("**Stands Alone:**")[1].split("\n- ")[0]
    assert "2 points off intent, spec or plan" in criterion, "one breach should leave a theme at 8, which passes"
    assert "3 points off intent, not 2" in criterion, "a vague Success should take intent below 8, which blocks"
    for bullet in ("Read Separately", "Name, Then Count", "Success Answers Problem"):
        assert f"**{bullet}:**" in rule, f"the saving rule should have a {bullet} bullet"
        assert bullet.lower() in criterion, f"the hook's prompt should check {bullet}"
