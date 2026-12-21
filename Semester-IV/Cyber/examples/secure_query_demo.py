#!/usr/bin/env python3
"""Local SQLite demonstration: unsafe SQL construction vs parameter binding.
The vulnerable function is a teaching example only; the safe function is used
for the actual query and checked with assertions.
"""
import sqlite3

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE users (username TEXT PRIMARY KEY, role TEXT NOT NULL)")
connection.executemany(
    "INSERT INTO users (username, role) VALUES (?, ?)",
    [("alice", "student"), ("bob", "admin")],
)

# Do not execute this string-concatenation pattern in a real application.
def unsafe_query(username: str) -> str:
    return "SELECT username, role FROM users WHERE username = '" + username + "'"

# Correct: keep SQL structure separate from untrusted values.
def safe_query(username: str):
    return connection.execute(
        "SELECT username, role FROM users WHERE username = ?", (username,)
    ).fetchall()

rows = safe_query("alice")
assert rows == [("alice", "student")]
probe = "' OR '1'='1"
assert safe_query(probe) == []
print("Normal lookup:", rows)
print("Unsafe concatenated SQL (shown, not executed):", unsafe_query(probe))
print("Injection-shaped input returned rows with parameters:", safe_query(probe))
print("Parameterized-query assertions: PASS")
connection.close()
