#!/usr/bin/env python3
"""Write one day's Claude Code prompts from history.jsonl to a markdown table, with secrets masked.

Reads ``history.jsonl`` from the Claude config directory (``CLAUDE_CONFIG_DIR``, or ``~/.claude`` when unset), keeps
the entries for one local-time date, and writes ``<output-dir>/YYYY_MM_DD_claude_prompts.md``.

Usage::

    python3 scripts/capture_session_prompts.py [--date YYYY-MM-DD] [--output-dir DIR] [--force]
"""

from __future__ import annotations

import argparse
import json
import os
import re
from datetime import date, datetime
from pathlib import Path

# Credential formats masked before any prompt text reaches the report
SECRET_PATTERNS = [
    re.compile(r"A[KS]IA[0-9A-Z]{16}"),
    # a whole pasted key, header to footer, or to the end of the prompt when the footer is missing
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----.*?(?:-----END [A-Z ]*PRIVATE KEY-----|$)", re.S),
    re.compile(r"gh[pousr]_[A-Za-z0-9]{36}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{22,}"),
    re.compile(r"glpat-[\w-]{20,}(?:\.\w+)*"),
    re.compile(r"npm_[A-Za-z0-9]{36}"),
    re.compile(r"pypi-AgE[\w-]{50,}"),
    re.compile(r"(?:xox[abprs]|xapp-\d)-[A-Za-z0-9-]+"),
    # a JWT: a header and a payload, which both start as encoded JSON, then a signature
    re.compile(r"eyJ[\w-]{10,}\.eyJ[\w-]{10,}\.[\w-]*"),
    # not straight after a letter, digit, _ or -, so a word such as task-runner isn't masked, unless that letter ends an
    # escaped newline or tab, as in pasted JSON
    re.compile(r"(?:(?<![\w-])|(?<=\\[nrt]))sk-[A-Za-z0-9_-]{20,}"),
    re.compile(r"AIza[0-9A-Za-z_-]{35}"),
    re.compile(r"(?:(?<!\w)|(?<=\\[nrt]))[rs]k_live_[0-9A-Za-z]{16,}"),
    # Hugging Face, SendGrid, Databricks, Atlassian, a Google client secret and a Slack webhook
    re.compile(r"hf_[A-Za-z0-9]{34}"),
    re.compile(r"SG\.[\w-]{16,32}\.[\w-]{32,64}"),
    re.compile(r"dapi[a-f0-9]{32}(?:-\d)?"),
    re.compile(r"ATATT3[\w=-]{100,}"),
    re.compile(r"GOCSPX-[\w-]{28}"),
    re.compile(r"(?:https?://)?hooks\.slack\.com/(?:services|workflows|triggers)/[\w+/-]{20,}"),
]
# The password in scheme://user:password@host, up to the last @ before a space, since a password can hold an @ or a /
# Up to 5 digits then a / or quote are a port, as in http://localhost:3000/@ann, so such a password isn't masked
URL_PASSWORD = re.compile(r"""(://[^\s:/]*:)(?!\d{1,5}[/"'`])\S+(?=@)""")
# 20 or more characters, so the next word in "bearer authentication" isn't masked
BEARER_TOKEN = re.compile(r"(?i)(bearer\s+)[\w.~+/=-]{20,}")
# The password in curl's -u user:password, up to the closing quote if it's quoted. The scan for -u stays in one
# command: it steps over an escaped character or a whole quoted string, and stops at a line end, |, ;, && or a new curl
CURL_LOGIN = re.compile(
    r"""(\bcurl\b(?:\\[\s\S]|"(?:[^"\\]|\\[\s\S])*"|'[^']*'|(?!\bcurl\b|&&)[^\\"'\n|;])*?"""
    r"""(?<=\s)(?:-\w*u|--user|--proxy-user)[\s=]*(["'])?[^\s:"']+:)"""
    r"""(?(2)(?:(?!\2).)+|[^\s"']+)"""
)
# What can follow a closing quote: perhaps an outer quote, then a space, the end, or punctuation that ends a value
VALUE_END = r"""(?=["']?(?:[\s,;)\]}>&|`]|[.:?!]?(?:\s|$)))"""
# Keeps the key name, including env-style ones such as DB_PASSWORD and quoted ones in JSON, and masks only a value of 8
# or more characters: a quoted one up to its closing quote, or the rest of the line when it's unclear where that is, as
# in 'one'\''value' or escaped JSON, and any other up to the next space, but not a URL password that's already masked
# The key can also be a flag with a space after it, such as --password, unless another flag comes next
# PWD is often the working folder, so its value is kept when it starts like a path, such as /, ~/ or $HOME/, unless it
# follows a ; as in a connection string
# "pass" only counts after a _, as in DB_PASS, or as a flag, so "bypass" and "first-pass" are kept
KEY_NAME = r"(?:password|passwd|passphrase|pwd|_pass(?![a-z])|secret|token|(?:api|account)[ _-]?key)"
# A bold label, such as **Password:** or **Password**:, often starts ordinary text, so its value must hold a digit
SEPARATOR = r"(?:\*\*(?=:\s*\S*\d))?\s*(?::=|=>|[:=])(?:\*\*(?=\s*\S*\d))?\s*"
KEY_VALUE_SECRET = re.compile(
    rf"""(?i)(\b(?!(?<!;)(?:OLD)?PWD["']?{SEPARATOR}["']?(?:~?/|\$(?:[({{]|\w+/)))\w*{KEY_NAME}\w*\\*["'`]?{SEPARATOR}"""
    rf"""|(?<![\w-])--?(?:[\w-]*{KEY_NAME}|(?:[\w-]+-)?pass)\s+(?!-))(?!\[REDACTED\]@)"""
    rf"""(?:"(?:[^"\\]|\\.){{8,}}"{VALUE_END}|'(?:[^'\\]|\\.){{8,}}'{VALUE_END}"""
    rf"""|(?!(?:"[^"]{{0,7}}"|'[^']{{0,7}}'){VALUE_END})(?:["'\\].{{7,}}|\S{{8,}}))"""
)
REDACTED = "[REDACTED]"


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse the command-line arguments, defaulting to today and the current folder."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--date", type=date.fromisoformat, default=date.today(), help="YYYY-MM-DD, default today")
    parser.add_argument(
        "--output-dir", type=Path, default=Path.cwd(), help="folder to write to, default the current one"
    )
    parser.add_argument("--force", action="store_true", help="overwrite an existing report for the same date")
    return parser.parse_args(argv)


def read_prompts(history_file: Path, target_date: date) -> list[dict]:
    """Return the entries stamped on the target local date, skipping malformed lines."""
    if not history_file.exists():
        return []
    entries = []
    for line in history_file.read_text(encoding="utf-8").splitlines():
        try:
            entry = json.loads(line)
        except json.JSONDecodeError:
            continue
        if "timestamp" in entry and datetime.fromtimestamp(entry["timestamp"] / 1000).date() == target_date:
            entries.append(entry)
    return entries


def mask_secrets(text: str) -> str:
    """Replace any known credential format, URL or curl password, bearer token and password-like value with a marker."""
    for pattern in SECRET_PATTERNS:
        text = pattern.sub(REDACTED, text)
    for pattern in (URL_PASSWORD, BEARER_TOKEN, CURL_LOGIN, KEY_VALUE_SECRET):
        text = pattern.sub(rf"\1{REDACTED}", text)
    return text


def table_cell(text: str) -> str:
    """Make text safe for one markdown table cell, escaping pipes and collapsing whitespace."""
    return " ".join(text.replace("|", "\\|").split())


def render_report(entries: list[dict], target_date: date) -> str:
    """Render the entries as a markdown table of time, project folder and masked prompt."""
    lines = [
        f"# 📊 Claude prompts for {target_date}",
        "",
        f"**Purpose:** every prompt sent to Claude Code on {target_date}, in local time, with secrets masked.",
        "",
        "| # | Time | Project | Prompt |",
        "|---|---|---|---|",
    ]
    for number, entry in enumerate(entries, 1):
        moment = datetime.fromtimestamp(entry["timestamp"] / 1000)
        project = Path(entry.get("project") or "-").name
        prompt = table_cell(mask_secrets(entry.get("display", "")))
        lines.append(f"| {number} | {moment:%H:%M} | {table_cell(project)} | {prompt} |")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    """Write the report, returning 1 without writing when one exists for the date and --force wasn't given."""
    args = parse_args(argv)
    config_dir = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")
    entries = read_prompts(config_dir / "history.jsonl", args.date)
    if not entries:
        print(f"No prompts found for {args.date}")
        return 0
    output_path = args.output_dir / f"{args.date:%Y_%m_%d}_claude_prompts.md"
    # a report may hold the user's own edits, so never replace one without --force
    if output_path.exists() and not args.force:
        print(f"{output_path} already exists and may hold your edits; re-run with --force to overwrite it")
        return 1
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(render_report(entries, args.date), encoding="utf-8")
    print(f"Wrote {len(entries)} prompts to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
