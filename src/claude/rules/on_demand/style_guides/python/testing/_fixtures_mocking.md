# 🔧 Pytest Fixtures & Mocking

**Purpose:** Establish fixtures and mocking conventions for isolating code under test and reducing duplication.

---

## 🔧 Pytest Fixtures

### `monkeypatch` — Mock Environment Variables and Module Attributes

```python
def test_parse_args_defaults(monkeypatch):
    # Override sys.argv for this test
    monkeypatch.setattr("sys.argv", ["airbyte_connection_creator.py"])
    args = parse_args()
    assert args.config is None
```

### `tmp_path` — Create Temporary Directory for Test Files

```python
def test_run_dry_run_plans_but_does_not_create(tmp_path):
    inventory_path = tmp_path / "connection_inventory.yaml"
    log_path = tmp_path / "connection_migration_log.yaml"
    inventory_path.write_text("...")
    ConnectionMigrator(client).run(
        apply=False,
        inventory_path=str(inventory_path),
        log_path=str(log_path),
    )
    assert not log_path.exists()
```

---

### Setup Helpers

Set up shared test data with the team's helper pattern, in [`_testing_team_conventions.md`](../_testing_team_conventions.md).

---

## 🎭 Mocking

**Use `MagicMock` for External Dependencies:**

```python
from unittest.mock import MagicMock


def test_migrate_calls_client_create_source(tmp_path):
    client = MagicMock()
    client.create_source.return_value = {"sourceId": "s1"}

    # When we call migrate, it should call client.create_source
    ConnectionMigrator(client).migrate(_entry())

    # Assert the mock was called
    client.create_source.assert_called_once()
```

### Mock Assertions — Verify Interactions

```python
# Assert called exactly once
client.create_source.assert_called_once()

# Assert called with specific arguments
client.create_source.assert_called_once_with({"name": "Salesforce"})

# Assert not called
client.create_source.assert_not_called()
```

**Why:** Mocking isolates the code being tested from its dependencies. Mock assertions verify the code interacts with dependencies correctly.

## 📞 Called By

This rule is invoked by [`rules/on_demand/style_guides/python/testing.md`](../testing.md), for pytest fixtures & mocking.
