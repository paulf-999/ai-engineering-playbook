"""Tests that every ADR in docs/decisions/adr/log/ states a Status and a valid Risk level, so none can skip either."""

import re

import pytest
from _paths import REPO_ROOT

ADR_DIR = REPO_ROOT / "docs" / "decisions" / "adr" / "log"
STATUS = re.compile(r"^- \*\*Status:\*\* (proposed|accepted|superseded by \d{4})$", re.MULTILINE)
RISK_LEVEL = re.compile(r"^- \*\*(?i:Risk level):\*\* (low-risk|medium-risk|high-risk)$", re.MULTILINE)


@pytest.mark.parametrize("adr", sorted(ADR_DIR.glob("[0-9][0-9][0-9][0-9]_*.md")), ids=lambda path: path.name)
def test_adr_states_status_and_risk_level(adr):
    """An ADR missing either field, or using a value outside the allowed list, fails."""
    text = adr.read_text()
    assert STATUS.search(text), f"{adr.name}: add '- **Status:**' with an allowed value"
    assert RISK_LEVEL.search(text), f"{adr.name}: add '- **Risk Level:**' with an allowed value"
