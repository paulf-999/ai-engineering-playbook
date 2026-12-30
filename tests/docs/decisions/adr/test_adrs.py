"""Tests that every ADR in docs/decisions/adr/log/ states a Status and a valid Risk level, so none can skip either."""

import re

from _paths import REPO_ROOT
from _problems import assert_no_problems

ADR_DIR = REPO_ROOT / "docs" / "decisions" / "adr" / "log"
STATUS = re.compile(r"^- \*\*Status:\*\* (proposed|accepted|superseded by \d{4})$", re.MULTILINE)
RISK_LEVEL = re.compile(r"^- \*\*(?i:Risk level):\*\* (low-risk|medium-risk|high-risk)$", re.MULTILINE)


def field_problems(adr):
    """Return each field the ADR lacks, or gives a value outside the allowed list."""
    fields = {"Status": STATUS, "Risk Level": RISK_LEVEL}
    text = adr.read_text()
    return [f"add '- **{name}:**' with an allowed value" for name, field in fields.items() if not field.search(text)]


def test_adrs_state_status_and_risk_level():
    """An ADR missing either field, or using a value outside the allowed list, fails."""
    assert_no_problems(sorted(ADR_DIR.glob("[0-9][0-9][0-9][0-9]_*.md")), field_problems)
