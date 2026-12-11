# Claude generated for proof of Indexes

import sqlite3

conn = sqlite3.connect("instance/bank.db")
queries = {
    "Report: owner + dates": "SELECT * FROM accounts WHERE owner_id = 1 AND creation_date >= '2026-01-01' AND creation_date <= '2026-12-31'",
    "Report: type + dates": "SELECT * FROM accounts WHERE type_id = 1 AND creation_date >= '2026-01-01' AND creation_date <= '2026-12-31'",
    "Transactions for account 1": "SELECT * FROM transactions WHERE source_account = 1 OR destination_account = 1",
}
for name, sql in queries.items():
    print(name)
    for row in conn.execute("EXPLAIN QUERY PLAN " + sql):
        print("   ", row[3])