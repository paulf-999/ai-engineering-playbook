"""Checks every skill's contract states a valid maturity, and its group's index shows the same one."""

import pytest
import yaml
from _paths import REPO_ROOT

SKILLS_DIR = REPO_ROOT / "src" / "claude" / "skills"
CONTRACTS = sorted(SKILLS_DIR.glob("*/*/skill.contract.yaml"))
MATURITIES = {"experimental", "stable", "deprecated"}


@pytest.mark.parametrize("contract", CONTRACTS, ids=lambda path: path.parent.name)
def test_index_shows_the_contract_maturity(contract):
    """The contract's maturity is one of the 3 values, and the skill's index row shows it in the second column."""
    maturity = yaml.safe_load(contract.read_text()).get("maturity")
    assert maturity in MATURITIES, f"set maturity in {contract} to one of {sorted(MATURITIES)}"

    skill, index = contract.parent.name, contract.parents[1] / "README.md"
    [row] = [line for line in index.read_text().splitlines() if f"]({skill}/SKILL.md) |" in line]
    assert row.split("|")[2].strip() == maturity.capitalize(), f"match {skill}'s row in {index} to its contract"
