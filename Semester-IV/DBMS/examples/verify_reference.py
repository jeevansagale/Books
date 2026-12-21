#!/usr/bin/env python3
"""Independent, dependency-free checks for the DBMS pilot guide.

This validates the finite examples used in the guide. It is not a MySQL or
MongoDB engine and does not claim to execute SQL/MQL statements.
"""
from collections import defaultdict

# Running dataset: simplified college course registration.
students = [
    {"student_id": 101, "name": "Aditi Shah", "dept_id": 10},
    {"student_id": 102, "name": "Rohan Patil", "dept_id": 10},
    {"student_id": 103, "name": "Meera Iyer", "dept_id": 20},
    {"student_id": 104, "name": "Arjun Rao", "dept_id": 10},
]
courses = [
    {"course_id": "CS201", "title": "Database Systems", "credits": 4},
    {"course_id": "CS202", "title": "Algorithms", "credits": 4},
    {"course_id": "EC201", "title": "Digital Systems", "credits": 3},
]
enrollments = [
    {"student_id": 101, "course_id": "CS201", "term": "2026S", "grade": "A"},
    {"student_id": 101, "course_id": "CS202", "term": "2026S", "grade": "B"},
    {"student_id": 102, "course_id": "CS201", "term": "2026S", "grade": "A"},
    {"student_id": 103, "course_id": "EC201", "term": "2026S", "grade": "A"},
    {"student_id": 104, "course_id": "CS201", "term": "2026S", "grade": "B"},
]

# 1) Referential-integrity checks for the fixture.
student_ids = {s["student_id"] for s in students}
course_ids = {c["course_id"] for c in courses}
assert len(student_ids) == len(students)
assert len(course_ids) == len(courses)
assert all(e["student_id"] in student_ids and e["course_id"] in course_ids for e in enrollments)
assert len({(e["student_id"], e["course_id"], e["term"]) for e in enrollments}) == len(enrollments)

# 2) Independent aggregation oracle for GROUP BY course_id.
counts = defaultdict(int)
for row in enrollments:
    counts[row["course_id"]] += 1
course_counts = dict(sorted(counts.items()))
assert course_counts == {"CS201": 3, "CS202": 1, "EC201": 1}

# 3) Functional-dependency closure for R(Student, Instructor, Course).
# FDs: Instructor -> Course; (Student, Course) -> Instructor.
FDS = [({"I"}, {"C"}), ({"S", "C"}, {"I"})]
def closure(attrs, fds=FDS):
    result = set(attrs)
    changed = True
    while changed:
        changed = False
        for lhs, rhs in fds:
            if lhs <= result and not rhs <= result:
                result |= rhs
                changed = True
    return result
assert closure({"S", "I"}) == {"S", "I", "C"}
assert closure({"S", "C"}) == {"S", "C", "I"}
assert closure({"I"}) == {"I", "C"}
assert closure({"S"}) == {"S"}

# 4) Precedence graph for the schedule in the guide.
# S = R1(A), W1(A), R2(A), W2(A), R2(B), W2(B), R1(B), W1(B)
operations = [("R", 1, "A"), ("W", 1, "A"), ("R", 2, "A"), ("W", 2, "A"),
              ("R", 2, "B"), ("W", 2, "B"), ("R", 1, "B"), ("W", 1, "B")]
edges = set()
for i, (op1, t1, item1) in enumerate(operations):
    for op2, t2, item2 in operations[i + 1:]:
        if item1 == item2 and t1 != t2 and (op1 == "W" or op2 == "W"):
            edges.add((t1, t2))
assert edges == {(1, 2), (2, 1)}

def has_cycle(nodes, edges):
    adjacency = {node: [] for node in nodes}
    indegree = {node: 0 for node in nodes}
    for source, target in edges:
        adjacency[source].append(target)
        indegree[target] += 1
    queue = [node for node in nodes if indegree[node] == 0]
    visited = 0
    while queue:
        node = queue.pop()
        visited += 1
        for nxt in adjacency[node]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)
    return visited != len(nodes)
assert has_cycle({1, 2}, edges) is True

# 5) Atomic bank-transfer arithmetic sanity check.
source, destination, amount = 5000, 2000, 750
assert amount > 0 and source >= amount
source_after, destination_after = source - amount, destination + amount
assert source_after + destination_after == source + destination
assert (source_after, destination_after) == (4250, 2750)

print("Fixture integrity: PASS (4 students, 3 courses, 5 enrollments)")
print(f"Enrollment counts by course: {course_counts}")
print("FD closures: key(S,I)=S,I,C; key(S,C)=S,C,I; I+=I,C")
print(f"Precedence edges: {sorted(edges)} -> cycle detected -> NOT conflict-serializable")
print(f"Transfer check: source={source_after}, destination={destination_after}, total={source_after + destination_after}")
print("All assertions: PASS")
