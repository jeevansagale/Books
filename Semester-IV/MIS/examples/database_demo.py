#!/usr/bin/env python3
"""Tiny MIS database demo using Python's built-in sqlite3 module.
Creates a local SQLite database from the synthetic retail order CSV and runs
one operational query plus one grouped management-report query.
"""
from pathlib import Path
import csv
import sqlite3

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "examples" / "retail_orders.csv"
DB_PATH = ROOT / "examples" / "mis_demo.sqlite"

if DB_PATH.exists():
    DB_PATH.unlink()  # deterministic rebuild of this disposable teaching DB

with sqlite3.connect(DB_PATH) as con:
    con.execute("""
        CREATE TABLE orders (
            order_id INTEGER PRIMARY KEY,
            order_date TEXT NOT NULL,
            region TEXT NOT NULL,
            channel TEXT NOT NULL,
            category TEXT NOT NULL,
            product TEXT NOT NULL,
            quantity INTEGER NOT NULL CHECK (quantity > 0),
            unit_price_inr INTEGER NOT NULL CHECK (unit_price_inr >= 0),
            unit_cost_inr INTEGER NOT NULL CHECK (unit_cost_inr >= 0),
            payment_method TEXT NOT NULL
        )
    """)
    with CSV_PATH.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = [(
            int(r["order_id"]), r["order_date"], r["region"], r["channel"],
            r["category"], r["product"], int(r["quantity"]),
            int(r["unit_price_inr"]), int(r["unit_cost_inr"]),
            r["payment_method"]
        ) for r in reader]
    con.executemany("""
        INSERT INTO orders VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, rows)

    daily_ops = con.execute("""
        SELECT order_id, order_date, product, quantity,
               quantity * unit_price_inr AS line_revenue
        FROM orders WHERE order_id = ?
    """, (1001,)).fetchone()

    management_report = con.execute("""
        SELECT substr(order_date, 1, 7) AS month,
               COUNT(*) AS order_count,
               SUM(quantity * unit_price_inr) AS revenue_inr
        FROM orders
        GROUP BY substr(order_date, 1, 7)
        ORDER BY month
    """).fetchall()

    total = con.execute(
        "SELECT SUM(quantity * unit_price_inr) FROM orders"
    ).fetchone()[0]

    assert len(rows) == 12
    assert int(total) == 33869
    assert daily_ops[0] == 1001 and int(daily_ops[4]) == 1598
    assert [int(r[2]) for r in management_report] == [6990, 9986, 16893]

print("Database: examples/mis_demo.sqlite")
print("Rows inserted:", len(rows))
print("Operational lookup (order 1001):", daily_ops)
print("Monthly management report:")
for month, count, revenue in management_report:
    print(f"  {month}: orders={count}, revenue_INR={int(revenue):,}")
print(f"Total revenue (INR): {int(total):,}")
print("All assertions: PASS")
