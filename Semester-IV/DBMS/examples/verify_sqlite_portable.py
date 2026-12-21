#!/usr/bin/env python3
"""Portable relational cross-check using Python's built-in SQLite engine.

This is deliberately NOT presented as a MySQL 8.4 test. It validates a small
portable subset of the college-registration schema and query semantics.
"""
from __future__ import annotations
import sqlite3

con = sqlite3.connect(":memory:")
con.execute("PRAGMA foreign_keys = ON")

con.executescript("""
CREATE TABLE department (
    dept_id INTEGER PRIMARY KEY,
    dept_name TEXT NOT NULL UNIQUE
);
CREATE TABLE student (
    student_id INTEGER PRIMARY KEY,
    full_name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    dept_id INTEGER NOT NULL REFERENCES department(dept_id),
    join_year INTEGER NOT NULL CHECK(join_year BETWEEN 2000 AND 2100)
);
CREATE TABLE instructor (
    instructor_id INTEGER PRIMARY KEY,
    instructor_name TEXT NOT NULL,
    dept_id INTEGER NOT NULL REFERENCES department(dept_id)
);
CREATE TABLE course (
    course_id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    credits INTEGER NOT NULL CHECK(credits BETWEEN 1 AND 10),
    dept_id INTEGER NOT NULL REFERENCES department(dept_id),
    instructor_id INTEGER NOT NULL REFERENCES instructor(instructor_id)
);
CREATE TABLE enrollment (
    student_id INTEGER NOT NULL REFERENCES student(student_id),
    course_id TEXT NOT NULL REFERENCES course(course_id),
    term TEXT NOT NULL,
    grade TEXT,
    PRIMARY KEY(student_id, course_id, term)
);
INSERT INTO department VALUES
 (10, 'Computer Engineering'),
 (20, 'Electronics and Telecommunication');
INSERT INTO student VALUES
 (101, 'Aditi Shah', 'aditi@example.edu', 10, 2025),
 (102, 'Rohan Patil', 'rohan@example.edu', 10, 2025),
 (103, 'Meera Iyer', 'meera@example.edu', 20, 2025),
 (104, 'Arjun Rao', 'arjun@example.edu', 10, 2025);
INSERT INTO instructor VALUES
 (501, 'Dr Rao', 10), (502, 'Prof Nair', 20);
INSERT INTO course VALUES
 ('CS201', 'Database Systems', 4, 10, 501),
 ('CS202', 'Design and Analysis of Algorithms', 4, 10, 501),
 ('EC201', 'Digital Systems', 3, 20, 502);
INSERT INTO enrollment VALUES
 (101, 'CS201', '2026S', 'A'),
 (101, 'CS202', '2026S', 'B'),
 (102, 'CS201', '2026S', 'A'),
 (103, 'EC201', '2026S', 'A'),
 (104, 'CS201', '2026S', 'B');
""")

# Fixture integrity
counts = {
    "students": con.execute("SELECT COUNT(*) FROM student").fetchone()[0],
    "courses": con.execute("SELECT COUNT(*) FROM course").fetchone()[0],
    "enrollments": con.execute("SELECT COUNT(*) FROM enrollment").fetchone()[0],
}
assert counts == {"students": 4, "courses": 3, "enrollments": 5}, counts

# GROUP BY + HAVING
by_course = con.execute("""
SELECT course_id, COUNT(*) AS enrollment_count
FROM enrollment GROUP BY course_id ORDER BY course_id
""").fetchall()
assert by_course == [("CS201", 3), ("CS202", 1), ("EC201", 1)], by_course
having = con.execute("""
SELECT course_id, COUNT(*) AS n
FROM enrollment GROUP BY course_id HAVING COUNT(*) >= 2
""").fetchall()
assert having == [("CS201", 3)], having

# INNER JOIN and LEFT JOIN row counts
inner_count = con.execute("""
SELECT COUNT(*) FROM enrollment e
JOIN student s ON s.student_id=e.student_id
JOIN course c ON c.course_id=e.course_id
""").fetchone()[0]
left_count = con.execute("""
SELECT COUNT(*) FROM student s
LEFT JOIN enrollment e ON e.student_id=s.student_id
""").fetchone()[0]
assert inner_count == 5, inner_count
assert left_count == 5, left_count

# EXISTS and NOT EXISTS
exists_ids = [r[0] for r in con.execute("""
SELECT s.student_id FROM student s
WHERE EXISTS (SELECT 1 FROM enrollment e WHERE e.student_id=s.student_id)
ORDER BY s.student_id
""")]
not_exists_ids = [r[0] for r in con.execute("""
SELECT s.student_id FROM student s
WHERE NOT EXISTS (SELECT 1 FROM enrollment e WHERE e.student_id=s.student_id)
ORDER BY s.student_id
""")]
assert exists_ids == [101, 102, 103, 104], exists_ids
assert not_exists_ids == [], not_exists_ids

# Set operations available in SQLite; equivalent result-set semantics.
union_ids = [r[0] for r in con.execute("""
SELECT student_id FROM enrollment WHERE course_id='CS201'
UNION
SELECT student_id FROM enrollment WHERE course_id='CS202'
ORDER BY student_id
""")]
assert union_ids == [101, 102, 104], union_ids

# Scalar subquery
above_avg = [r[0] for r in con.execute("""
SELECT course_id FROM course
WHERE credits > (SELECT AVG(credits) FROM course)
ORDER BY course_id
""")]
assert above_avg == ["CS201", "CS202"], above_avg

# View semantics for a simple one-table view
con.execute("CREATE VIEW v_student_basic AS SELECT student_id, full_name FROM student")
view_count = con.execute("SELECT COUNT(*) FROM v_student_basic").fetchone()[0]
assert view_count == 4, view_count

print("SQLite portable-query cross-check: PASS")
print(f"Fixture counts: {counts}")
print(f"GROUP BY counts: {dict(by_course)}")
print(f"HAVING count >= 2: {having}")
print(f"INNER JOIN rows: {inner_count}; LEFT JOIN rows: {left_count}")
print(f"EXISTS students: {exists_ids}; NOT EXISTS students: {not_exists_ids}")
print(f"UNION CS201 ∪ CS202 student IDs: {union_ids}")
print(f"Courses above average credits: {above_avg}")
print(f"Simple view row count: {view_count}")
print("All SQLite assertions: PASS")
con.close()
