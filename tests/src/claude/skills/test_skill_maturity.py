"""Checks every skill's contract states a valid maturity, and its group's index shows the same one."""

import yaml
from _paths import REPO_ROOT
from _problems import assert_no_problems

SKILLS_DIR = REPO_ROOT / "src" / "claude" / "skills"
CONTRACTS = sorted(SKILLS_DIR.glob("*/*/skill.contract.yaml"))
MATURITIES = {"experimental", "stable", "deprecated"}


def maturity_problems(contract):
    """Return a problem if the contract's maturity isn't an allowed value, or the skill's index row differs."""
    maturity = yaml.safe_load(contract.read_text()).get("maturity")
    if maturity not in MATURITIES:
        return [f"set maturity to one of {sorted(MATURITIES)}"]

    skill, index = contract.parent.name, contract.parents[1] / "README.md"
    [row] = [line for line in index.read_text().splitlines() if f"]({skill}/SKILL.md) |" in line]
    shown = row.split("|")[2].strip()
    return [] if shown == maturity.capitalize() else [f"match {skill}'s row in {index} to its contract"]


def test_indexes_show_each_contract_maturity():
    """Each contract's maturity is one of the 3 values, and the skill's index row shows it in the second column."""
    assert_no_problems(CONTRACTS, maturity_problems)
