-- DBMS Pilot - SQL query and lab bank
-- Target: MySQL Community Server 8.4 LTS
-- NOT EXECUTED in this build environment (no MySQL server/client installed).
USE dbms_pilot;

-- Lab 2: optional user creation (run as an administrator; replace password).
-- CREATE USER 'dbms_student'@'localhost' IDENTIFIED BY 'CHANGE_THIS_PASSWORD';
-- GRANT SELECT, INSERT, UPDATE, DELETE ON dbms_pilot.* TO 'dbms_student'@'localhost';
-- SHOW GRANTS FOR 'dbms_student'@'localhost';

-- Lab 2: basic inspection
SHOW TABLES;
DESCRIBE student;
SELECT * FROM student ORDER BY student_id;

-- Lab 3: constraints (negative test; run separately and expect a constraint error)
-- INSERT INTO enrollment (student_id, course_id, term, grade)
-- VALUES (999, 'CS201', '2026S', 'A');

-- Lab 4: operators, pattern matching, membership
SELECT student_id, full_name
FROM student
WHERE full_name LIKE 'A%' AND dept_id IN (10, 20);

-- Lab 5: GROUP BY, HAVING, EXISTS, NOT EXISTS
SELECT course_id, COUNT(*) AS enrolled
FROM enrollment
GROUP BY course_id
HAVING COUNT(*) >= 2;

SELECT s.student_id, s.full_name
FROM student AS s
WHERE EXISTS (
  SELECT 1 FROM enrollment AS e
  WHERE e.student_id = s.student_id
);

SELECT s.student_id, s.full_name
FROM student AS s
WHERE NOT EXISTS (
  SELECT 1 FROM enrollment AS e
  WHERE e.student_id = s.student_id
);

-- Lab 6: INNER JOIN and LEFT JOIN
SELECT s.full_name, c.title, e.term, e.grade
FROM enrollment AS e
JOIN student AS s ON s.student_id = e.student_id
JOIN course AS c ON c.course_id = e.course_id
ORDER BY s.student_id, c.course_id;

SELECT s.student_id, s.full_name, e.course_id
FROM student AS s
LEFT JOIN enrollment AS e ON e.student_id = s.student_id
ORDER BY s.student_id;

-- Set operations: MySQL 8.4 supports UNION, INTERSECT and EXCEPT.
SELECT student_id FROM enrollment WHERE course_id = 'CS201'
UNION
SELECT student_id FROM enrollment WHERE course_id = 'CS202';

SELECT student_id FROM enrollment WHERE course_id = 'CS201'
INTERSECT
SELECT student_id FROM enrollment WHERE term = '2026S';

SELECT student_id FROM student
EXCEPT
SELECT student_id FROM enrollment;

-- Lab 7: nested query and scalar subquery
SELECT course_id, title
FROM course
WHERE credits > (SELECT AVG(credits) FROM course);

-- View: updatable only when MySQL's view restrictions are satisfied.
CREATE OR REPLACE VIEW v_student_basic AS
SELECT student_id, full_name, email, dept_id
FROM student;

SELECT * FROM v_student_basic;
-- Simple single-table view may be updatable; aggregate/join/derived views may not be.
-- UPDATE v_student_basic SET email = 'new@example.edu' WHERE student_id = 101;

-- Index demonstration
CREATE INDEX idx_student_department ON student(dept_id);
EXPLAIN SELECT student_id, full_name FROM student WHERE dept_id = 10;

-- Lab 2: ALTER, UPDATE, DELETE, TRUNCATE, DROP distinction.
-- These statements modify data/schema. Keep destructive ones commented during practice.
-- ALTER TABLE student ADD COLUMN phone VARCHAR(20) NULL;
-- UPDATE student SET email = 'aditi.new@example.edu' WHERE student_id = 101;
-- DELETE FROM enrollment WHERE student_id = 104 AND course_id = 'CS201' AND term = '2026S';
-- TRUNCATE TABLE enrollment;
-- DROP TABLE enrollment;

-- Lab 1: normalization and ER-to-table work is documented in the guide.
-- Lab 10 is MongoDB MapReduce; see the .js files and deprecation note.
