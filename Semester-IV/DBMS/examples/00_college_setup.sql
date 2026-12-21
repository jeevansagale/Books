-- DBMS Pilot - College registration schema
-- Target: MySQL Community Server 8.4 LTS (InnoDB)
-- Status in this pilot: NOT EXECUTED against a MySQL server.
-- Safe to re-run: CREATE IF NOT EXISTS + deterministic upserts.

CREATE DATABASE IF NOT EXISTS dbms_pilot
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_0900_ai_ci;
USE dbms_pilot;

CREATE TABLE IF NOT EXISTS department (
  dept_id INT PRIMARY KEY,
  dept_name VARCHAR(60) NOT NULL UNIQUE
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS student (
  student_id INT PRIMARY KEY,
  full_name VARCHAR(100) NOT NULL,
  email VARCHAR(120) NOT NULL UNIQUE,
  dept_id INT NOT NULL,
  join_year SMALLINT NOT NULL,
  CONSTRAINT fk_student_department
    FOREIGN KEY (dept_id) REFERENCES department(dept_id)
    ON UPDATE CASCADE ON DELETE RESTRICT,
  CONSTRAINT chk_student_join_year CHECK (join_year BETWEEN 2000 AND 2100)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS instructor (
  instructor_id INT PRIMARY KEY,
  instructor_name VARCHAR(100) NOT NULL,
  dept_id INT NOT NULL,
  CONSTRAINT fk_instructor_department
    FOREIGN KEY (dept_id) REFERENCES department(dept_id)
    ON UPDATE CASCADE ON DELETE RESTRICT
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS course (
  course_id VARCHAR(10) PRIMARY KEY,
  title VARCHAR(100) NOT NULL,
  credits TINYINT UNSIGNED NOT NULL,
  dept_id INT NOT NULL,
  instructor_id INT NOT NULL,
  CONSTRAINT fk_course_department
    FOREIGN KEY (dept_id) REFERENCES department(dept_id)
    ON UPDATE CASCADE ON DELETE RESTRICT,
  CONSTRAINT fk_course_instructor
    FOREIGN KEY (instructor_id) REFERENCES instructor(instructor_id)
    ON UPDATE CASCADE ON DELETE RESTRICT,
  CONSTRAINT chk_course_credits CHECK (credits BETWEEN 1 AND 10)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS enrollment (
  student_id INT NOT NULL,
  course_id VARCHAR(10) NOT NULL,
  term CHAR(5) NOT NULL,
  grade VARCHAR(2),
  PRIMARY KEY (student_id, course_id, term),
  CONSTRAINT fk_enrollment_student
    FOREIGN KEY (student_id) REFERENCES student(student_id)
    ON UPDATE CASCADE ON DELETE CASCADE,
  CONSTRAINT fk_enrollment_course
    FOREIGN KEY (course_id) REFERENCES course(course_id)
    ON UPDATE CASCADE ON DELETE RESTRICT,
  CONSTRAINT chk_enrollment_grade
    CHECK (grade IS NULL OR grade IN ('O','A+','A','B+','B','C','P','F'))
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS bank_account (
  account_id INT PRIMARY KEY,
  account_holder VARCHAR(100) NOT NULL,
  balance DECIMAL(12,2) NOT NULL,
  CONSTRAINT chk_account_balance CHECK (balance >= 0)
) ENGINE=InnoDB;

INSERT INTO department (dept_id, dept_name) VALUES
  (10, 'Computer Engineering'),
  (20, 'Electronics and Telecommunication')
AS new
ON DUPLICATE KEY UPDATE dept_name = new.dept_name;

INSERT INTO student (student_id, full_name, email, dept_id, join_year) VALUES
  (101, 'Aditi Shah', 'aditi@example.edu', 10, 2025),
  (102, 'Rohan Patil', 'rohan@example.edu', 10, 2025),
  (103, 'Meera Iyer', 'meera@example.edu', 20, 2025),
  (104, 'Arjun Rao', 'arjun@example.edu', 10, 2025)
AS new
ON DUPLICATE KEY UPDATE
  full_name = new.full_name, email = new.email,
  dept_id = new.dept_id, join_year = new.join_year;

INSERT INTO instructor (instructor_id, instructor_name, dept_id) VALUES
  (501, 'Dr Rao', 10),
  (502, 'Prof Nair', 20)
AS new
ON DUPLICATE KEY UPDATE
  instructor_name = new.instructor_name, dept_id = new.dept_id;

INSERT INTO course (course_id, title, credits, dept_id, instructor_id) VALUES
  ('CS201', 'Database Systems', 4, 10, 501),
  ('CS202', 'Design and Analysis of Algorithms', 4, 10, 501),
  ('EC201', 'Digital Systems', 3, 20, 502)
AS new
ON DUPLICATE KEY UPDATE
  title = new.title, credits = new.credits,
  dept_id = new.dept_id, instructor_id = new.instructor_id;

INSERT INTO enrollment (student_id, course_id, term, grade) VALUES
  (101, 'CS201', '2026S', 'A'),
  (101, 'CS202', '2026S', 'B'),
  (102, 'CS201', '2026S', 'A'),
  (103, 'EC201', '2026S', 'A'),
  (104, 'CS201', '2026S', 'B')
AS new
ON DUPLICATE KEY UPDATE grade = new.grade;

INSERT INTO bank_account (account_id, account_holder, balance) VALUES
  (9001, 'Aditi Shah', 5000.00),
  (9002, 'Rohan Patil', 2000.00)
AS new
ON DUPLICATE KEY UPDATE
  account_holder = new.account_holder,
  balance = new.balance;

-- First checks after setup:
SELECT COUNT(*) AS student_count FROM student;
SELECT course_id, COUNT(*) AS enrollment_count
FROM enrollment
GROUP BY course_id
ORDER BY course_id;
