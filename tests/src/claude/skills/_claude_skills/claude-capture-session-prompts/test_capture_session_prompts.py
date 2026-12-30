"""claude-capture-session-prompts' script keeps one date's prompts, masks secrets and never overwrites a report unasked.

Sample secrets are built by joining pieces, so this file holds no literal that secret scanners would flag.
"""

import importlib.util
import json
from datetime import datetime

import pytest
from _paths import REPO_ROOT

SKILL = REPO_ROOT / "src/claude/skills/_claude_skills/claude-capture-session-prompts"
SCRIPT = SKILL / "scripts/capture_session_prompts.py"
spec = importlib.util.spec_from_file_location("capture_session_prompts", SCRIPT)
capture = importlib.util.module_from_spec(spec)
spec.loader.exec_module(capture)


def stamp(text: str) -> int:
    """Return a local-time 'YYYY-MM-DD HH:MM' as a millisecond timestamp, as history.jsonl stores it."""
    return int(datetime.strptime(text, "%Y-%m-%d %H:%M").timestamp() * 1000)


@pytest.fixture
def config_dir(tmp_path, monkeypatch):
    """A Claude config directory whose history.jsonl holds prompts from two dates and one malformed line."""
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path))
    lines = [
        json.dumps({"display": "fix the | pipe", "timestamp": stamp("2026-11-18 09:05"), "project": "/r/playbook"}),
        "not json",
        json.dumps({"display": "yesterday's prompt", "timestamp": stamp("2026-11-17 23:59")}),
    ]
    (tmp_path / "history.jsonl").write_text("\n".join(lines), encoding="utf-8")
    return tmp_path


def test_writes_only_the_target_dates_prompts(config_dir, tmp_path):
    """A report holds only the target date's prompts, one row each, skipping malformed lines."""
    assert capture.main(["--date", "2026-11-18", "--output-dir", str(tmp_path / "out")]) == 0
    report = (tmp_path / "out/2026_11_18_claude_prompts.md").read_text(encoding="utf-8")
    assert "| 1 | 09:05 | playbook | fix the \\| pipe |" in report, (
        "the row should hold time, project and escaped prompt"
    )
    assert "yesterday" not in report, "a prompt from another date leaked into the report"


@pytest.mark.parametrize(
    "secret",
    [
        "AKIA" + "ABCDEFGHIJKLMNOP",
        "AS" + "IA" + "ABCDEFGHIJKLMNOP",
        "gl" + "pat-" + "h" * 20,
        "gl" + "pat-" + "h" * 27 + ".01.abc123def",
        "np" + "m_" + "i" * 36,
        "py" + "pi-AgEIcHlwaS5vcmc" + "j" * 60,
        "xa" + "pp-1-A0" + "K" * 20,
        "ey" + "J" + "l" * 20 + ".ey" + "J" + "m" * 20 + "." + "n" * 30,
        "gh" + "p_" + "a" * 36,
        "github" + "_pat_" + "b" * 30,
        "xo" + "xb-" + "1234-abcd",
        "sk" + "-ant-" + "c" * 24,
        "sk" + "-proj-" + "d" * 24,
        "AI" + "za" + "e" * 35,
        "sk" + "_live_" + "f" * 16,
        "rk" + "_live_" + "g" * 16,
        "h" + "f_" + "o" * 34,
        "S" + "G." + "p" * 22 + "." + "q" * 43,
        "da" + "pi" + "0a" * 16 + "-2",
        "ATA" + "TT3" + "r" * 180 + "=1A2B3C",
        "GOC" + "SPX-" + "s" * 28,
        "https://hooks.slack" + ".com/services/T000/B000/" + "t" * 24,
        "-----BEGIN " + "RSA PRIVATE" + " KEY-----\nMIIEabc\n-----END " + "RSA PRIVATE" + " KEY-----",
    ],
)
def test_masks_known_secret_formats(secret):
    """Each known credential format is masked."""
    assert capture.mask_secrets(f"use {secret} here") == "use [REDACTED] here", "a secret survived masking"


@pytest.mark.parametrize(
    "key", ["password", "DB_PASSWORD", "GITHUB_TOKEN", "pwd", "PGPASSWD", "DB_PASS", "AccountKey", "passphrase"]
)
def test_masks_a_password_value_but_keeps_its_key(key):
    """A password-like value is masked, and its key name kept, including env-style names."""
    assert capture.mask_secrets(f"{key} = " + "hunter2hunter2") == f"{key} = [REDACTED]"


@pytest.mark.parametrize(
    ("text", "masked"),
    [
        ('{"api_key": "' + "g" * 12 + '", "user": "ann"}', '{"api_key": [REDACTED], "user": "ann"}'),
        ("{'api_key': '" + "h" * 12 + "'}", "{'api_key': [REDACTED]}"),
        ('{"password": "' + 'two words"}', '{"password": [REDACTED]}'),
        ('{"password":"' + 'esc\\"aped-quote"}', '{"password":[REDACTED]}'),
        ("PASSWORD=" + "hunter2hunter2", "PASSWORD=[REDACTED]"),
        ("PASSWORD='" + "abcdefgh'\\''tail'", "PASSWORD=[REDACTED]"),
        ("\"host=db password='" + "correct horse battery'\"", '"host=db password=[REDACTED]"'),
        ("Is password='" + "correct horse battery'? Yes", "Is password=[REDACTED]? Yes"),
        ('PASSWORD="' + 'abc"-longer tail', "PASSWORD=[REDACTED]"),
        ('"{\\"password\\": \\"' + 'correct horse\\"}"', '"{\\"password\\": [REDACTED]'),
        ('{"token":"abc","user":"ann"}', '{"token":"abc","user":"ann"}'),
        ("login --password " + "hunter2hunter2 --user ann", "login --password [REDACTED] --user ann"),
        ("x --api-key '" + "two words here' -v", "x --api-key [REDACTED] -v"),
        ("x -db-token " + "abcdefgh1", "x -db-token [REDACTED]"),
        ("Server=db;Pwd=" + "$uperSecret99", "Server=db;Pwd=[REDACTED]"),
        ("Server=db;Pwd=" + "/uperSecret99", "Server=db;Pwd=[REDACTED]"),
        ("token := " + '"abcdefgh1"', "token := [REDACTED]"),
        ("{ :password => '" + "abcdefgh1' }", "{ :password => [REDACTED] }"),
        ("**Password:** " + "abcdefgh1", "**Password:** [REDACTED]"),
        ("**Password**: " + "abcdefgh1", "**Password**: [REDACTED]"),
        ("my `API key`: " + "abcdefgh1", "my `API key`: [REDACTED]"),
        ("x --db-pass " + "abcdefgh1", "x --db-pass [REDACTED]"),
    ],
    ids=[
        "json",
        "single_quoted",
        "with_a_space",
        "with_an_escaped_quote",
        "upper_case_key",
        "shell_quoted",
        "nested_quotes",
        "before_a_question_mark",
        "text_after_the_quote",
        "escaped_json",
        "short",
        "flag",
        "quoted_flag",
        "one_dash_flag",
        "pwd_starting_with_a_dollar",
        "pwd_starting_with_a_slash",
        "colon_equals",
        "arrow",
        "bold_label",
        "bold_label_before_the_colon",
        "label_with_a_space",
        "pass_flag",
    ],
)
def test_masks_a_whole_quoted_value(text, masked):
    """A quoted secret is masked to its closing quote, or the line's end if that's unclear, and a short one is kept."""
    assert capture.mask_secrets(text) == masked


@pytest.mark.parametrize("escape", ["\\n", "\\r", "\\t"])
@pytest.mark.parametrize("key", ["sk" + "-ant-" + "c" * 24, "sk" + "_live_" + "f" * 16], ids=["sk", "stripe"])
def test_masks_a_key_after_an_escaped_newline(key, escape):
    """A key straight after an escaped newline or tab, as in pasted JSON, is masked."""
    assert capture.mask_secrets(f"log{escape}{key}") == f"log{escape}[REDACTED]"


@pytest.mark.parametrize(
    ("text", "masked"),
    [
        ("connect to postgres://ann:" + "pw1@db:5432/app now", "connect to postgres://ann:[REDACTED]@db:5432/app now"),
        ("redis://:" + "pw1@cache", "redis://:[REDACTED]@cache"),
        ("mysql://ann:" + "p@ss:w#rd@db/app", "mysql://ann:[REDACTED]@db/app"),
        ("mysql://ann:" + "2024#abc@db/app", "mysql://ann:[REDACTED]@db/app"),
        ("https://x-access-token:" + "pw1@example.com/r", "https://x-access-token:[REDACTED]@example.com/r"),
        ("smtp://ann@example.com:" + "pw1@mail:25", "smtp://ann@example.com:[REDACTED]@mail:25"),
        ("mysql://ann:" + "p/w@db/app", "mysql://ann:[REDACTED]@db/app"),
        ("-H 'Authorization: Bearer " + "a1B2." * 5 + "'", "-H 'Authorization: Bearer [REDACTED]'"),
        ("log\\nBearer " + "x" * 20, "log\\nBearer [REDACTED]"),
    ],
    ids=[
        "url",
        "url_with_no_user",
        "at_sign_in_password",
        "starts_like_a_port",
        "token_as_user",
        "email_as_user",
        "slash_in_password",
        "bearer_header",
        "bearer_at_20_after_an_escaped_newline",
    ],
)
def test_masks_a_url_password_or_bearer_token(text, masked):
    """A connection URL's password, or a bearer token of 20 or more characters, is masked, and nothing else."""
    assert capture.mask_secrets(text) == masked


@pytest.mark.parametrize(
    ("text", "masked"),
    [
        ("curl -u ann:" + "pw1 https://x.com", "curl -u ann:[REDACTED] https://x.com"),
        ("curl -s \\\n  --user 'ann:" + "two words' x.com", "curl -s \\\n  --user 'ann:[REDACTED]' x.com"),
        ('curl -su "a@b.com:' + 'pw1" x.com', 'curl -su "a@b.com:[REDACTED]" x.com'),
        (
            "curl -H 'Type: json; charset=utf-8' -u ann:" + "pw1 x.com",
            "curl -H 'Type: json; charset=utf-8' -u ann:[REDACTED] x.com",
        ),
        (
            'curl -d "{\n \\"a\\": 1; | }" -u ann:' + "pw1 x.com",
            'curl -d "{\n \\"a\\": 1; | }" -u ann:[REDACTED] x.com',
        ),
        ("curl x.com?a=1&b=2 \\\n-u ann:" + "pw1", "curl x.com?a=1&b=2 \\\n-u ann:[REDACTED]"),
    ],
    ids=[
        "short_flag",
        "quoted_on_the_next_line",
        "joined_flags",
        "after_a_quoted_semicolon",
        "after_a_quoted_body",
        "after_an_ampersand_at_a_line_start",
    ],
)
def test_masks_a_curl_login(text, masked):
    """The password in curl's user:password option is masked, and the user name kept."""
    assert capture.mask_secrets(text) == masked


@pytest.mark.parametrize(
    "text",
    [
        "open https://example.com:8080/docs and http://localhost:3000",
        "see https://medium.com/@ann/post:1 or https://example.com/a:b@c",
        "open http://localhost:3000/@ann and https://example.com:8080/a?to=ann@example.com",
        "clone ssh://git@github.com/org/repo.git",
        "see http://localhost:3000, then email ann@example.com",
        "bearer authentication and bearer " + "x" * 19,
        "PWD=/Users/ann/project OLDPWD='~/some/folder' pwd: $HOME/project",
        "run --password --interactive, or --max-tokens 100000000",
        "an access-token authentication flow",
        "docker run -u 1000:1000 app; curl x.com | docker run --user 1000:1000 app",
        "curl x.com && docker run -u 1000:1000 app",
        "tests_passed: everything, first-pass: reviewing, bypass = something",
        "**Secrets:** description of them, and **Tokens**: approximate",
    ],
    ids=[
        "ports",
        "at_sign_in_path",
        "port_and_at_sign",
        "user_only",
        "email_after_a_url",
        "bearer_under_20",
        "working_folder",
        "flag_with_no_value",
        "hyphenated_word",
        "docker_user",
        "docker_user_after_a_curl",
        "words_with_pass",
        "bold_label_with_no_digit",
    ],
)
def test_keeps_ordinary_text(text):
    """A URL with no password, a short value after bearer, a folder in PWD and a flag with no value are kept."""
    assert capture.mask_secrets(text) == text


def test_keeps_a_hyphenated_name():
    """A long hyphenated name that only contains sk- isn't mistaken for a key."""
    text = "see task-runner-configuration-file-for-the-vm"
    assert capture.mask_secrets(text) == text


def test_keeps_an_existing_report_unless_forced(config_dir, tmp_path):
    """An existing report is kept unless --force is passed."""
    report = tmp_path / "2026_11_18_claude_prompts.md"
    report.write_text("my edits", encoding="utf-8")
    args = ["--date", "2026-11-18", "--output-dir", str(tmp_path)]
    assert capture.main(args) == 1, "an existing report should stop the run"
    assert report.read_text(encoding="utf-8") == "my edits", "the user's edits were overwritten"
    assert capture.main([*args, "--force"]) == 0
    assert "09:05" in report.read_text(encoding="utf-8"), "--force should replace the report"
