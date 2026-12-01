"""Independent local teaching contracts for migration and event reconciliation."""

from contextlib import closing
import sqlite3

import pytest


@pytest.fixture
def ledger(tmp_path):
    with closing(sqlite3.connect(tmp_path / "ledger.sqlite")) as db:
        with db:
            db.execute("CREATE TABLE legacy_orders (id TEXT PRIMARY KEY, credit_minor INTEGER)")
            db.execute("CREATE TABLE orders (id TEXT PRIMARY KEY, credit_minor INTEGER NOT NULL)")
            db.execute("CREATE TABLE events (id TEXT PRIMARY KEY, delta_minor INTEGER NOT NULL)")
        yield db


def migrate_snapshot(db):
    """In this teaching contract a missing historical credit explicitly means zero."""
    with db:
        db.execute(
            "INSERT INTO orders SELECT id, COALESCE(credit_minor, 0) FROM legacy_orders "
            "WHERE id NOT IN (SELECT id FROM orders)"
        )


def apply_credit_event(db, event_id, delta):
    """Repeat delivery of an identical immutable event credits its delta once."""
    with db:
        db.execute(
            "INSERT INTO events VALUES (?, ?) ON CONFLICT(id) DO NOTHING",
            (event_id, delta),
        )


def test_historical_snapshot_and_rerun_preserve_ids_and_total(ledger):
    ledger.executemany("INSERT INTO legacy_orders VALUES (?, ?)", [
        ("old-null", None), ("old-zero", 0), ("old-credit", 1200)
    ])
    ledger.execute("INSERT INTO orders VALUES ('new-record', 2400)")
    for _ in range(2):
        migrate_snapshot(ledger)
        assert dict(ledger.execute("SELECT * FROM orders")) == {
            "old-null": 0, "old-zero": 0, "old-credit": 1200, "new-record": 2400
        }
        assert ledger.execute("SELECT SUM(credit_minor) FROM orders").fetchone()[0] == 3600


@pytest.mark.parametrize("delivery", [
    pytest.param(["e1", "e1", "e2"], id="duplicate-before-next-event"),
    pytest.param(["e2", "e1", "e1"], id="duplicate-after-reordered-delivery"),
])
def test_replayed_ledger_entries_reconcile(ledger, delivery):
    amounts = {"e1": 1200, "e2": 2400}
    for event_id in delivery:
        apply_credit_event(ledger, event_id, amounts[event_id])
    assert dict(ledger.execute("SELECT * FROM events")) == amounts
    assert ledger.execute("SELECT SUM(delta_minor) FROM events").fetchone()[0] == 3600
