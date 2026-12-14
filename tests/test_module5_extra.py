"""Module 5, extra tests: two clicks at the same moment, and a few odd tokens."""

import sqlite3
import threading
from contextlib import closing

from links import check_token, make_token, record_decision

KEY = b"k" * 32
NOW = 1_800_000_000


def test_two_clicks_at_the_same_moment_record_one_decision(tmp_path):
    database = tmp_path / "claims.db"
    with closing(sqlite3.connect(database)) as conn, conn:
        conn.execute("CREATE TABLE claims (claim_id TEXT PRIMARY KEY, status TEXT, decided_by TEXT)")
        conn.execute("INSERT INTO claims VALUES ('EXP-0035', 'manager_review', '')")

    start = threading.Barrier(2)  # holds both threads until both are ready
    results = {}

    def click(new_status):
        with closing(sqlite3.connect(database, timeout=10, isolation_level=None)) as conn:
            start.wait()
            conn.execute("BEGIN IMMEDIATE")  # the same transaction approvals.py uses
            results[new_status] = record_decision(conn, "EXP-0035", new_status)
            conn.execute("COMMIT")

    threads = [threading.Thread(target=click, args=(status,)) for status in ("approved", "rejected")]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()

    assert sorted(results.values()) == [False, True]
    winner = next(status for status, first in results.items() if first)
    with closing(sqlite3.connect(database)) as conn:
        assert conn.execute("SELECT status, decided_by FROM claims").fetchone() == (winner, "manager")


def test_odd_tokens_are_refused():
    token = make_token("EXP-0035", "approve", NOW + 3600, KEY)
    payload, signature = token.rsplit(".", 1)
    assert check_token(token, KEY, NOW)[0] == "ok"
    for odd in (f"{payload}.{signature.upper()}",                        # capital letters
                token + "\n",                                            # an extra line
                token.replace(str(NOW + 3600), "0" + str(NOW + 3600))):  # a leading zero
        assert check_token(odd, KEY, NOW) == ("invalid", "", "")
