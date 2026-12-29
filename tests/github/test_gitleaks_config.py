"""Tests the repo's own gitleaks rule, which finds passwords inside connection URLs."""

import re
import tomllib

import pytest
from _paths import REPO_ROOT

CONFIG = tomllib.loads((REPO_ROOT / ".gitleaks.toml").read_text())


def finds_password(password, url="postgres://app:{}@db.example.com/sales"):
    """Return whether the rule flags the URL once this password replaces its {}, so no full URL sits in this file."""
    rule = next(rule for rule in CONFIG["rules"] if rule["id"] == "connection-url-password")
    match = re.search(rule["regex"], url.format(password))
    allowed = [regex for allowlist in rule["allowlists"] for regex in allowlist["regexes"]]
    return bool(match) and not any(re.search(regex, match[1]) for regex in allowed)


def test_config_keeps_the_built_in_rules():
    """Without useDefault, this file would replace every built-in rule with its own one."""
    assert CONFIG["extend"]["useDefault"] is True, "useDefault must be true, or gitleaks drops its built-in rules"


@pytest.mark.parametrize("password", ["sunshine2026", "k7Qw2mXz9", "p%40ss:word"])
def test_flags_a_password_in_a_connection_url(password):
    """Everyday-word, random and encoded passwords are all flagged."""
    assert finds_password(password), f"{password} wasn't flagged"


def test_flags_a_password_with_no_username():
    """Redis URLs often hold a password alone."""
    assert finds_password("sunshine2026", url="redis://:{}@cache:6379/0"), "a URL with no username wasn't flagged"


def test_ignores_a_port_with_no_password():
    """A port also follows a colon, but isn't a password, even with an @ later in the URL."""
    assert not finds_password("8080", url="http://localhost:{}/users/a@example.com"), "a port was flagged"


@pytest.mark.parametrize("placeholder", ["<password>", "${DB_PASSWORD}", "{password}", "password"])
def test_ignores_a_placeholder(placeholder):
    """An example URL with a stand-in for the password isn't flagged."""
    assert not finds_password(placeholder), f"{placeholder} was flagged"
