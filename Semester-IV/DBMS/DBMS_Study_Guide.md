::: {.cover}
# DATABASE MANAGEMENT SYSTEMS
## Exam-ready study and practical reference guide

**Course:** BCE24PC08 · S.Y. B.Tech Computer Engineering · Semester IV  
**Institution / regulation:** PCCOE · Regulation 2023 · syllabus context 2026–27  
**Audience:** Second-year undergraduate Computer Engineering  
**Version:** 2.0 · **Prepared:** 21 December 2026  
**Theory target:** MySQL Community Server 8.4.13.1 LTS  
**NoSQL target:** MongoDB Community Server 8.0.41 / `mongosh`  
**Build pipeline:** Path B · Pandoc 3.1.11.1 · WeasyPrint 68.0 · PyMuPDF 1.26.7  
**Tested on:** Python 3.13.5 for calculations; document built with the versions above. Database servers unavailable.  
**Execution status:** Python verification executed; MySQL and MongoDB examples not executed in this environment.

**Purpose:** one coherent guide for understanding DBMS theory, writing SQL, solving normalization and transaction problems, completing practicals, and preparing 7–8 mark answers.
:::

> **Source limitation.** This guide is based on the DBMS syllabus transcription and DBMS prompt supplied in this conversation. The original university syllabus PDF was not uploaded, so the wording and marks scheme have not been independently compared with the primary PDF. A discrepancy register is included near the end.

## How to use this guide

1. Read the concept and diagram first; then trace the running college-registration example.
2. Run the supplied setup script in a **disposable** MySQL or MongoDB practice instance. The scripts are version-targeted but are **not represented as executed** in this build.
3. For exam preparation, use the boxed answer structures: define the term, draw the labelled diagram/table, explain the steps, give one example, and conclude.
4. For practical preparation, use the ten-lab checklist and viva prompts. Do not run destructive commands on data you need.

### Course snapshot

| Item | Supplied course context |
|---|---:|
| Course code | BCE24PC08 |
| Credits | 5 |
| Teaching load | L = 3, P = 4; 45 lecture hours in the supplied detailed prompt |
| Marks | FA 40 + SA 60 + TW 50 + Oral 50 = 200 |
| Main outcomes | ER design; SQL; normalization; transaction management; NoSQL / MongoDB |

**Learning sequence:** model the data → create relations → query safely → normalize → reason about concurrent transactions → choose relational or NoSQL structures.

## Syllabus coverage map

| Unit | Syllabus coverage | Guide sections | Practical / self-study coverage |
|---|---|---|---|
| I | DBMS purpose, applications, views of data, languages, structure, data models | 1–2 | Architecture and data independence |
| I | ER/EER entities, attributes, relationships, constraints, keys, design issues/process, ER-to-table conversion | 3–4 | Lab 1: real problem → ERD → tables |
| I | Codd's relational paper | 5 | Self-study note and primary reference |
| II | SQL characteristics, data types, literals, DDL/DML/DCL/TCL, operators | 6–8 | Labs 2–4 |
| II | SELECT, clauses, predicates, joins, set membership/comparison, tuple variables, ordering | 9 | Labs 4, 6, 7 |
| II | Views, set operations, aggregates, SQL functions, nested queries | 10–11 | Labs 5–7 |
| II | Online shopping and why SQL survived | 12 | Self-study comparison |
| III | Relational model, attributes/domains, Codd's 12 rules, integrity constraints | 13–14 | Constraint examples |
| III | Good design, atomic domains, 1NF, 2NF, 3NF, BCNF | 15 | Lab 1: normalization |
| III | Aadhaar database design | 16 | Privacy-aware conceptual case study |
| IV | Transaction concept/states, ACID, schedules, serial schedules, conflict/view serializability | 17–18 | Schedule traces and precedence graph |
| IV | Recoverability, non-recoverable schedules, cascading aborts | 19 | Schedule classification |
| IV | Lock/timestamp control, deadlock handling | 20 | Lock table and wait-for graph |
| IV | Shadow paging and log-based recovery | 21 | Recovery trace |
| IV | Jim Gray and banking | 22 | Self-study case note |
| V | Distributed DB advantages/disadvantages, CAP | 23–24 | Architecture / partition example |
| V | Structured, semi-structured, unstructured; NoSQL types; BASE; ACID vs BASE; RDBMS vs NoSQL | 24 | Model-selection table |
| V | MongoDB CRUD, aggregation, MapReduce syntax | 25–26 | Labs 8–10 |
| V | WhatsApp / Instagram and Aadhaar case study | 27 | Self-study and source discipline |
| All | Ten listed practical assignments | 28 | SQL group and MongoDB group |
| All | Exam answers, revision, common errors | 29–31 | Model answers and checklists |

## Running example: college course registration

Use one database throughout the guide. A student may register for many courses, and each course may have many students. The many-to-many relationship is represented by the `ENROLLMENT` relation.

![Figure 1. College registration ER model](diagrams/college_erd.svg){width=100%}

**Relational schema (PK = primary key; FK = foreign key):**

| Relation | Attributes | Key / relationship |
|---|---|---|
| `DEPARTMENT` | `dept_id`, `dept_name` | PK `dept_id`; `dept_name` unique |
| `STUDENT` | `student_id`, `full_name`, `email`, `dept_id`, `join_year` | PK `student_id`; FK `dept_id` |
| `INSTRUCTOR` | `instructor_id`, `instructor_name`, `dept_id` | PK `instructor_id`; FK `dept_id` |
| `COURSE` | `course_id`, `title`, `credits`, `dept_id`, `instructor_id` | PK `course_id`; FKs to department and instructor |
| `ENROLLMENT` | `student_id`, `course_id`, `term`, `grade` | Composite PK (`student_id`, `course_id`, `term`); two FKs |

The setup data contains four students, three courses and five enrollments. The guide's Python reference checker validates those counts, key uniqueness, referential integrity, selected functional-dependency closures, a precedence-graph example, and a transfer arithmetic invariant. It does **not** emulate a MySQL or MongoDB server.

## Contents

| Part | Jump to |
|---|---|
| Unit I — Database foundations and ER modelling | [Unit I](#unit-i) |
| Unit II — SQL and relational querying | [Unit II](#unit-ii) |
| Unit III — Relational model and normalization | [Unit III](#unit-iii) |
| Unit IV — Transactions, concurrency and recovery | [Unit IV](#unit-iv) |
| Unit V — Distributed databases, NoSQL and MongoDB | [Unit V](#unit-v) |
| Ten practical assignments | [Practical workbook](#practical-workbook) |
| Model answers and revision | [Exam preparation](#exam-preparation) |
| Verification and references | [Verification](#verification) |

---

---

# UNIT I — Database foundations and ER modelling {#unit-i}

## 1. DBMS fundamentals

A **database** is an organized collection of related data. A **database management system (DBMS)** is software that defines, stores, retrieves, updates and controls access to that data. A **database system** includes the database, DBMS, applications, users, procedures and underlying hardware.

| File-based approach | DBMS approach |
|---|---|
| Each application may maintain its own files | Shared, managed data with controlled access |
| Duplication can cause inconsistent copies | Constraints and transactions help maintain consistency |
| Application code handles file formats and recovery | DBMS provides query, authorization, concurrency and recovery services |
| Ad hoc querying is difficult | Declarative query languages such as SQL are available |

**Why use a DBMS?** Controlled redundancy, data sharing, integrity constraints, authorization, concurrent access, backup/recovery, data independence and standardized query interfaces. A DBMS also adds cost and complexity: it needs administration, storage, tuning and operational care.

### Views of data and data independence

- **Physical/internal level:** how bytes, pages, files and indexes are organized.
- **Logical/conceptual level:** which entities, attributes, relationships and constraints exist.
- **External/view level:** the subset or representation exposed to a particular user/application.
- **Physical data independence:** changing storage structures without changing the conceptual schema or application meaning.
- **Logical data independence:** changing the conceptual schema while preserving required external views and application contracts. It is generally harder to achieve.

![Figure 2. Three-schema architecture](diagrams/three_schema.svg){width=92%}

**Example:** adding a B-tree index on `STUDENT(dept_id)` is normally a physical-level change. Adding a required column to a logical table is a logical-level change and may require updating dependent views or applications.

::: {.callout .exam}
**7–8 mark answer pattern — DBMS and three-schema architecture**  
Define database, DBMS and database system. Explain the three levels with a labelled diagram. Define logical and physical data independence and give one example of each. Close with the benefits of abstraction: users need not manage low-level storage details.
:::

## 2. Data models, DBMS languages and system structure

A **data model** is a set of concepts used to describe data, relationships, constraints and operations.

| Model | Main representation | Example / use |
|---|---|---|
| Hierarchical | Tree; one parent per child in its basic form | Directory-like structures |
| Network | Records connected by set/pointer relationships | Complex navigational relationships |
| Relational | Relations (tables), tuples (rows), attributes (columns) | MySQL, PostgreSQL |
| Entity–relationship | Conceptual entities and relationships | Database design before implementation |
| Object-oriented | Objects, identity, state and behavior | Domain models with complex objects |
| Document | Self-contained documents, often JSON-like | MongoDB |
| Key–value | Key maps to a value | Cache and session storage |
| Graph | Nodes and edges | Relationship-heavy queries |
| Wide-column | Rows with flexible column families | Large distributed workloads |

### Database languages

| Language family | Purpose | Typical statements |
|---|---|---|
| DDL | Define or alter schema objects | `CREATE`, `ALTER`, `DROP` |
| DML | Read and modify rows | `SELECT`, `INSERT`, `UPDATE`, `DELETE` |
| DCL | Control privileges | `GRANT`, `REVOKE` |
| TCL | Control transactions | `START TRANSACTION`, `COMMIT`, `ROLLBACK`, `SAVEPOINT` |

The exact classification of `SELECT` can differ between teaching taxonomies; in practical SQL it is the query statement and is often grouped with DML. Use the classification expected by the course while understanding the operation itself.

### Simplified DBMS components

A DBMS commonly contains a query processor (parser, validator and optimizer), execution engine, storage manager, buffer manager, transaction/concurrency manager, recovery manager, catalog/metadata and authorization mechanisms. Product architectures vary; the diagram is a conceptual pipeline, not a promise that every engine has identical internal modules.

![Figure 3. Simplified query-processing pipeline](diagrams/query_pipeline.svg){width=100%}

**Tuple / record / row:** one occurrence in a relation. **Attribute / field / column:** a named property. **Domain:** the allowed set of values for an attribute. **Catalog/data dictionary:** metadata describing database objects, columns, constraints and privileges.

## 3. ER modelling: entities, attributes, relationships and keys

An **entity** is a distinguishable real-world object or concept, such as a student. An **entity set** is a collection of entities of the same type. An **attribute** describes an entity or relationship. A **relationship** associates entities.

| ER concept | Meaning | Example |
|---|---|---|
| Simple attribute | Cannot be meaningfully divided for the model | `join_year` |
| Composite attribute | Has components | `address` → street, city, postal code |
| Single-valued | One value per entity occurrence | date of birth |
| Multivalued | Several values per entity | phone numbers |
| Derived | Computed from other stored facts | age derived from date of birth |
| Key attribute | Uniquely identifies an entity | `student_id` |
| Weak entity | Cannot be uniquely identified without an owner entity | dependent of an employee |

### Keys

- **Superkey:** any attribute set that uniquely identifies tuples; it may contain unnecessary attributes.
- **Candidate key:** a minimal superkey.
- **Primary key:** the candidate key chosen as the main identifier.
- **Alternate key:** a candidate key not chosen as primary.
- **Composite key:** a key containing more than one attribute.
- **Foreign key:** attribute(s) in one relation referencing a candidate/primary key in another (or the same) relation.

### Relationship constraints

**Cardinality** describes how many entities can participate: 1:1, 1:N or M:N. **Participation** describes whether participation is total/mandatory or partial/optional. Min–max notation can be written `(min,max)`, for example a student may have `(0,N)` enrollments and each enrollment has exactly `(1,1)` student.

**Design process:** collect requirements → identify entity sets → identify attributes and candidate keys → identify relationships and cardinalities → add integrity constraints → validate with representative queries and edge cases → convert to relations.

**Common design issues:** modelling a relationship as an entity when it has its own attributes; storing multivalued values in a single scalar column; confusing an attribute with an entity; omitting optionality; selecting a nonminimal key; and creating redundant relationships that can disagree.

## 4. ER/EER features and conversion to relations

**EER (Enhanced ER)** extends ER with concepts such as specialization/generalization, inheritance, disjoint/overlapping subclasses, total/partial completeness and aggregation. Example: `PERSON` can be generalized into `STUDENT` and `INSTRUCTOR`; a person may be assigned to one or both subclasses depending on the business rule.

### ER-to-relational mapping rules

| ER construct | Common relational mapping |
|---|---|
| Strong entity | One relation; simple attributes become columns; choose primary key |
| Composite attribute | Store its meaningful atomic components as columns |
| Multivalued attribute | Separate relation containing owner key + value; composite key often uses both |
| 1:1 relationship | Place a FK on one side, normally where participation is total; enforce `UNIQUE` as needed |
| 1:N relationship | Put the FK on the N-side |
| M:N relationship | Create a bridge relation with FKs to both sides; add relationship attributes |
| N-ary relationship | Create a relation containing FKs to participating entities and relationship attributes |
| Weak entity | Include owner PK as FK; combine owner key with partial key for primary key |
| Specialization | Choose a documented strategy: one table for hierarchy, one per subtype, or superclass + subclass tables |

**Running example:** `STUDENT` ↔ `COURSE` is M:N, so create `ENROLLMENT(student_id, course_id, term, grade)`. `grade` belongs to the registration relationship, not to the student or course alone.

::: {.callout .mistake}
**Common mistake:** storing `course_1`, `course_2`, `course_3` columns in `STUDENT`. This creates repeating groups, limits the number of courses, complicates searching and violates first normal form. Use a separate `ENROLLMENT` relation.
:::

## 5. Self-study: Codd's relational paper

E. F. Codd's paper *A Relational Model of Data for Large Shared Data Banks* was published in the June 1970 issue of *Communications of the ACM*. It proposed representing data using relations and separating users/applications from physical representation details. The IBM research record is listed in References [R5].

**Why it mattered:** it shifted database access toward a logical, declarative relational model, rather than requiring applications to navigate physical pointer structures. The idea underpins relational theory, SQL systems and logical data independence.

**Check your understanding:** What problem does data independence solve? Why is an M:N relationship represented by a bridge relation? What is the difference between a candidate key and a foreign key?

---

# UNIT II — SQL and relational querying {#unit-ii}

## 6. SQL: characteristics and advantages

**SQL (Structured Query Language)** is a declarative language for defining and manipulating relational data. A query states *what* result is required; the DBMS chooses an execution plan for *how* to obtain it.

Advantages include a standardized relational interface, expressive joins and aggregates, declarative queries, constraints, transaction support, views, access control and broad ecosystem support. SQL is not identical across vendors: data types, functions, identity syntax, procedural features and some operators vary.

## 7. Data types, literals and operators

### Practical MySQL type selection

| Family | Examples | Use |
|---|---|---|
| Integer | `TINYINT`, `SMALLINT`, `INT`, `BIGINT` | Counts, identifiers, whole numbers |
| Exact numeric | `DECIMAL(p,s)` | Money, fixed-precision quantities |
| Approximate numeric | `FLOAT`, `DOUBLE` | Approximate scientific values |
| Character | `CHAR(n)`, `VARCHAR(n)`, `TEXT` | Fixed/variable text |
| Date/time | `DATE`, `TIME`, `DATETIME`, `TIMESTAMP` | Calendar and time values |
| Binary | `BINARY`, `VARBINARY`, `BLOB` | Bytes and binary payloads |
| Boolean-like | `BOOLEAN` (alias-style usage) | Usually represented by a small integer type in MySQL |

Use `DECIMAL` rather than floating-point for currency-like values. Choose a column type from the domain and permitted range; do not use a string for every value.

**Literals:** numeric `42`; string `'Database'`; date `'2026-12-20'`; `NULL` for unknown/missing value. SQL string literals use single quotes. `NULL` is not equal to any value, including itself; use `IS NULL` or `IS NOT NULL`.

### Operator groups

| Group | Operators | Example |
|---|---|---|
| Arithmetic | `+ - * / %` | `credits * 2` |
| Comparison | `= <> != < <= > >=` | `credits >= 4` |
| Logical | `AND OR NOT` | `dept_id = 10 AND join_year >= 2025` |
| Membership | `IN`, `NOT IN` | `dept_id IN (10,20)` |
| Range | `BETWEEN ... AND ...` | `join_year BETWEEN 2024 AND 2026` |
| Pattern | `LIKE`, `%`, `_` | `full_name LIKE 'A%'` |
| Existence | `EXISTS`, `NOT EXISTS` | correlated subquery |
| Null test | `IS NULL`, `IS NOT NULL` | `grade IS NULL` |

`NOT IN` can behave unexpectedly when its subquery produces `NULL`; `NOT EXISTS` is often safer for anti-join logic.

## 8. DDL, DML, DCL and TCL

```sql
-- NOT EXECUTED in this build environment; MySQL 8.4.13.1 LTS target.
-- DDL: define schema
CREATE TABLE department (
  dept_id INT PRIMARY KEY,
  dept_name VARCHAR(60) NOT NULL UNIQUE
);
ALTER TABLE department ADD COLUMN campus VARCHAR(40);

-- DML: modify and query rows
INSERT INTO department (dept_id, dept_name) VALUES (10, 'Computer Engineering');
SELECT * FROM department;
UPDATE department SET dept_name = 'Computer Engineering' WHERE dept_id = 10;
DELETE FROM department WHERE dept_id = 10;

-- DCL: privileges (requires suitable administrative authority)
GRANT SELECT ON dbms_pilot.* TO 'dbms_reader'@'localhost';
REVOKE SELECT ON dbms_pilot.* FROM 'dbms_reader'@'localhost';

-- TCL: transactions
START TRANSACTION;
UPDATE bank_account SET balance = balance - 100 WHERE account_id = 9001;
ROLLBACK;
```

### Do not confuse DELETE, TRUNCATE and DROP

| Statement | Effect | `WHERE`? | Table definition remains? |
|---|---|---:|---:|
| `DELETE FROM t WHERE ...` | Removes selected rows | Yes | Yes |
| `DELETE FROM t` | Removes all rows, row-by-row semantics | No | Yes |
| `TRUNCATE TABLE t` | Empties the table using DDL-like semantics | No | Yes |
| `DROP TABLE t` | Removes the table object and its data | No | No |

Exact transactional and identity-reset behavior is DBMS-specific. In MySQL, `TRUNCATE TABLE` is DDL and causes an implicit commit; do not assume it can be rolled back like an ordinary `DELETE`.

### Minimal schema pattern

```sql
-- NOT EXECUTED in this build environment; MySQL 8.4.13.1 LTS target.
CREATE TABLE enrollment (
  student_id INT NOT NULL,
  course_id VARCHAR(10) NOT NULL,
  term CHAR(5) NOT NULL,
  grade VARCHAR(2),
  PRIMARY KEY (student_id, course_id, term),
  FOREIGN KEY (student_id) REFERENCES student(student_id),
  FOREIGN KEY (course_id) REFERENCES course(course_id)
) ENGINE = InnoDB;
```

A primary key is unique and not null. A foreign key enforces a reference to a matching parent key. In MySQL, InnoDB checks foreign keys and needs suitable indexes on referencing and referenced columns [R3].

::: {.callout .exam}
**Exam tip:** in a 7–8 mark question on SQL command types, state the purpose of each category, list at least three correct commands, and write one compact example. Do not classify `COMMIT` as DML; it is TCL.
:::

## 9. SELECT, filtering, joins and ordering

### Logical clause order

A useful conceptual order is:

`FROM / JOIN` → `WHERE` → `GROUP BY` → `HAVING` → `SELECT` → `DISTINCT` → `ORDER BY` → `LIMIT`.

This is a logical explanation, not the literal order in which the parser reads the SQL text. The written syntax begins with `SELECT`.

```sql
-- NOT EXECUTED in this build environment; MySQL 8.4.13.1 LTS target.
SELECT s.student_id, s.full_name, c.title, e.grade
FROM enrollment AS e
JOIN student AS s ON s.student_id = e.student_id
JOIN course  AS c ON c.course_id = e.course_id
WHERE e.term = '2026S'
ORDER BY s.full_name ASC, c.title ASC;
```

**Table aliases** (`s`, `c`, `e`) are tuple variables / range variables: they name a relation instance inside the query. Qualify columns when two joined tables share a column name.

### Join types

| Join | Result |
|---|---|
| `INNER JOIN` | Only matching row pairs |
| `LEFT JOIN` | Every left row, plus matching right columns; unmatched right columns become `NULL` |
| `RIGHT JOIN` | Every right row, plus matching left columns |
| `CROSS JOIN` | Cartesian product |
| Self join | One table joined to another instance of itself |

**Example — students and course registrations:** the query above returns one output row per matching enrollment. If a student is not enrolled, an inner join omits them; use `LEFT JOIN` from `student` when you need to retain all students.

### Set operations

| Operator | Meaning | Duplicate behavior by default |
|---|---|---|
| `UNION` | Rows in either result | Removes duplicates |
| `INTERSECT` | Rows common to both results | Removes duplicates |
| `EXCEPT` | Rows in first result but not second | Removes duplicates |

MySQL 8.4 documents all three set operators [R2]. Corresponding SELECT lists must be union-compatible: same number of columns and compatible types.

```sql
-- NOT EXECUTED in this build environment; MySQL 8.4.13.1 LTS target.
-- Students registered for CS201 or CS202
SELECT student_id FROM enrollment WHERE course_id = 'CS201'
UNION
SELECT student_id FROM enrollment WHERE course_id = 'CS202';

-- Students registered in both result sets
SELECT student_id FROM enrollment WHERE course_id = 'CS201'
INTERSECT
SELECT student_id FROM enrollment WHERE term = '2026S';

-- Students who have no enrollment row
SELECT student_id FROM student
EXCEPT
SELECT student_id FROM enrollment;
```

### Predicates and nested queries

```sql
-- NOT EXECUTED in this build environment; MySQL 8.4.13.1 LTS target.
-- Membership
SELECT full_name FROM student WHERE dept_id IN (10, 20);

-- Comparison with a scalar subquery
SELECT course_id, title
FROM course
WHERE credits > (SELECT AVG(credits) FROM course);

-- Correlated existence test
SELECT s.student_id, s.full_name
FROM student AS s
WHERE EXISTS (
  SELECT 1 FROM enrollment AS e
  WHERE e.student_id = s.student_id
);
```

- **Scalar subquery:** returns one value.
- **Row subquery:** returns one row with one or more columns.
- **Table subquery:** returns a relation-like result usable in `FROM`, `IN`, `EXISTS`, etc.
- **Correlated subquery:** refers to a column from an outer query; conceptually evaluated with respect to each outer row, though the optimizer may transform it.
- `EXISTS` tests whether at least one row exists; the selected expression inside `EXISTS` is not the value being returned.

::: {.callout .mistake}
**Common mistake:** comparing a value with `= (SELECT ...)` when the subquery can return multiple rows. Use `IN`, `ANY` / `SOME`, `ALL`, or rewrite the logic with a join/`EXISTS` as appropriate.
:::

## 10. Aggregate functions and grouping

Aggregate functions summarize rows: `COUNT`, `SUM`, `AVG`, `MIN`, `MAX`. Most aggregates ignore `NULL` input values; `COUNT(*)` counts rows, while `COUNT(column)` counts non-NULL values in that column.

```sql
-- NOT EXECUTED in this build environment; MySQL 8.4.13.1 LTS target.
SELECT course_id, COUNT(*) AS enrollment_count
FROM enrollment
GROUP BY course_id
HAVING COUNT(*) >= 2
ORDER BY enrollment_count DESC;
```

| Clause | Filters | Typical use |
|---|---|---|
| `WHERE` | Rows before grouping | Keep only one term / department |
| `HAVING` | Groups after aggregation | Keep courses with at least two registrations |

Do not put an aggregate predicate such as `COUNT(*) > 1` in `WHERE`. Use `HAVING`.

### Common SQL scalar functions

| Category | MySQL examples | Notes |
|---|---|---|
| String | `CONCAT`, `LOWER`, `UPPER`, `LENGTH`, `TRIM`, `SUBSTRING` | Character-set and byte-length details matter |
| Numeric | `ABS`, `ROUND`, `CEIL`, `FLOOR`, `MOD` | `ROUND` is not a substitute for exact numeric design |
| Date/time | `CURRENT_DATE`, `NOW`, `DATE_ADD`, `DATEDIFF` | Time zone and date/time type matter |
| Null handling | `COALESCE`, `IFNULL` | `COALESCE` is standard SQL style |
| Conditional | `CASE` | Works inside expressions and projections |

## 11. Views, indexes and query plans

A **view** is a named query that behaves like a virtual table. It can simplify repeated joins, expose a restricted projection and provide a stable query interface. A normal MySQL view stores the query definition rather than a separately indexed copy of the result.

```sql
-- NOT EXECUTED in this build environment; MySQL 8.4.13.1 LTS target.
CREATE OR REPLACE VIEW v_student_basic AS
SELECT student_id, full_name, email, dept_id
FROM student;

SELECT * FROM v_student_basic;
```

**Important correction to the supplied prompt:** MySQL supports some updatable views, subject to rules such as a one-to-one row mapping to underlying rows. Views containing aggregates or window functions are not updatable under the documented rules. Create indexes on the underlying base tables; do not teach “creating an index on a view” as a normal MySQL operation [R4].

An **index** is an auxiliary access structure that can reduce the rows/pages examined for suitable predicates and ordering. It costs storage and adds work to insert/update/delete operations. It is not automatically beneficial for every column.

```sql
-- NOT EXECUTED in this build environment; MySQL 8.4.13.1 LTS target.
CREATE INDEX idx_student_department ON student(dept_id);
EXPLAIN
SELECT student_id, full_name
FROM student
WHERE dept_id = 10;
```

`EXPLAIN` displays the optimizer's chosen plan estimate/structure. MySQL's `EXPLAIN ANALYZE` can execute a SELECT and report actual timing/row information; use it carefully because it runs the statement [R6].

## 12. Self-study: online shopping and why SQL survived

A simplified online shop may contain `CUSTOMER`, `PRODUCT`, `ORDER_HEADER`, `ORDER_ITEM`, `PAYMENT` and `INVENTORY`. One order has many order items; one product can appear in many order items. `ORDER_ITEM` resolves the M:N relation between orders and products and stores order-specific facts such as quantity and unit price at purchase time.

**Why SQL persists:** relational algebra provides a principled query model; SQL expresses filters, joins, grouping and constraints compactly; transactions support multi-step business operations; standards and vendor ecosystems enable portability at the conceptual level; decades of operational tooling and expertise reduce migration incentives. This does not mean SQL is ideal for every workload or that every SQL product behaves identically.

---

# UNIT III — Relational model and normalization {#unit-iii}

## 13. Relational model: formal vocabulary

A **relation** is a set of tuples over defined attributes; a database table is the practical representation. In the pure relational model, tuples are not ordered and duplicate tuples do not exist. SQL query results can contain duplicates unless `DISTINCT` or a set operator's default duplicate elimination is used.

| Term | Meaning |
|---|---|
| Relation schema | Relation name plus attributes and their domains |
| Tuple | One row/value assignment |
| Attribute | Named column in the schema |
| Domain | Allowed values for an attribute |
| Degree | Number of attributes |
| Cardinality | Number of tuples |
| NULL | SQL marker for missing/unknown/not-applicable information; not a normal domain value |

### Integrity constraints

| Constraint | Purpose | Example |
|---|---|---|
| Domain integrity | Values follow type/range/domain rules | `credits BETWEEN 1 AND 10` |
| Entity integrity | Primary key is unique and not null | `student_id PRIMARY KEY` |
| Referential integrity | FK references an existing parent key or is NULL if allowed | `enrollment.student_id` references `student.student_id` |
| Enterprise/business constraint | Rule specific to the organization | a student cannot register for the same course twice in one term |

The last example is implemented by the composite primary key `(student_id, course_id, term)`.

## 14. Codd's rules and good relational design

Codd published the twelve relational-DBMS rules in his 1985 *Computerworld* articles; the first article introduces the rules, and the follow-up discusses their evaluation. The familiar list has rules 1–12; **Rule 0** is an additional foundational rule that says a system must manage the database entirely through its relational capabilities [R16, R17]. The 1970 paper in [R5] is the foundational relational-model paper, not the source of the twelve-rule checklist.

| Rule | Short meaning |
|---:|---|
| 1 | Information rule: information is represented as values in tables |
| 2 | Guaranteed access: each atomic value is addressable by table, key and column |
| 3 | Systematic treatment of NULLs |
| 4 | Relational online catalog / active metadata |
| 5 | Comprehensive data sublanguage for definition, manipulation, integrity, authorization and transactions |
| 6 | View-updating rule: theoretically updatable views should be updatable |
| 7 | High-level insert, update and delete operations |
| 8 | Physical data independence |
| 9 | Logical data independence |
| 10 | Integrity independence: constraints belong in the catalog, not only in applications |
| 11 | Distribution independence |
| 12 | Nonsubversion: low-level access cannot bypass relational integrity rules |

These are ideals/criteria, not a simple feature checklist for declaring every modern product “fully relational”.

**Features of a good relational design:** clear attribute meaning, minimal avoidable redundancy, enforceable keys and constraints, lossless decompositions, dependency preservation where practical, sensible NULL use and queries that reflect business requirements.

## 15. Functional dependencies and normalization

A **functional dependency (FD)** `X → Y` means that in every valid instance of a relation, any two rows equal on attributes `X` must also be equal on attributes `Y`. `X` is the determinant. An FD is a statement about the rules of the data, not just an accidental pattern in a small sample.

### Running normalization example: one flat registration table

Suppose we store:

`REGISTRATION_FLAT(student_id, student_name, dept_id, dept_name, course_id, course_title, instructor_id, instructor_name, term, grade)`

Assume these business rules:

- `student_id → student_name, dept_id`
- `dept_id → dept_name`
- `course_id → course_title, instructor_id`
- `instructor_id → instructor_name`
- `(student_id, course_id, term) → grade`

The candidate key is `(student_id, course_id, term)` under these stated rules. The table repeats student, department, course and instructor facts for each registration.

### Anomalies

| Anomaly | What goes wrong |
|---|---|
| Update | Renaming a department requires updating many rows; one missed row creates disagreement |
| Insertion | A course cannot be stored until a student registers if the table requires registration facts |
| Deletion | Deleting the final registration for a course may accidentally delete the only stored course/instructor facts |

### Normal forms

**1NF — First Normal Form:** each attribute position contains one value from its domain; no repeating groups or arrays packed into a scalar field. The values must be atomic with respect to the intended model.

**2NF — Second Normal Form:** in 1NF, and every non-prime attribute is fully functionally dependent on every candidate key; no non-prime attribute depends on a proper subset of a candidate key. This is especially relevant to composite candidate keys.

**3NF — Third Normal Form:** for every nontrivial FD `X → A`, either `X` is a superkey or `A` is a prime attribute (belongs to some candidate key). The common teaching shorthand is “remove transitive dependencies of non-key attributes”, but the formal condition is more precise.

**BCNF — Boyce–Codd Normal Form:** for every nontrivial FD `X → Y`, `X` must be a superkey. BCNF is stricter than 3NF.

### Step-by-step decomposition

![Figure 7. Normalization pathway from a repeated registration record to separate relations](diagrams/normalization_map.svg){width=96%}


1. **1NF:** remove repeating groups; represent one registration per row. Our example already has single-valued columns, so assume it satisfies 1NF.
2. **2NF:** remove partial dependencies from the composite registration key. `student_id` determines student facts; `course_id` determines course facts. Move them to student/course relations.
3. **3NF:** remove transitive dependencies. `dept_id → dept_name` and `instructor_id → instructor_name` belong in their own relations.
4. **Result:** separate facts into `STUDENT`, `DEPARTMENT`, `COURSE`, `INSTRUCTOR` and `ENROLLMENT` with primary and foreign keys.

| Final relation | Key dependencies retained |
|---|---|
| `STUDENT(student_id, student_name, dept_id)` | `student_id → student_name, dept_id` |
| `DEPARTMENT(dept_id, dept_name)` | `dept_id → dept_name` |
| `INSTRUCTOR(instructor_id, instructor_name)` | `instructor_id → instructor_name` |
| `COURSE(course_id, course_title, instructor_id)` | `course_id → course_title, instructor_id` |
| `ENROLLMENT(student_id, course_id, term, grade)` | `(student_id, course_id, term) → grade` |

**Before → anomalies → FDs → decomposition → after** is the required normalization answer flow. Also check that the decomposition is lossless; a good decomposition should not invent spurious joined tuples.

### 3NF versus BCNF example

Consider `TEACHING(student_id, instructor_id, course_id)` under these explicit assumptions:

- `(student_id, course_id) → instructor_id`
- `instructor_id → course_id` (each instructor is assigned to exactly one course in this simplified model)

Candidate keys are `(student_id, course_id)` and `(student_id, instructor_id)`. `instructor_id` determines `course_id` but is not a superkey, so the relation violates BCNF. Because `course_id` is a prime attribute, this FD can satisfy the 3NF condition. Decompose into `INSTRUCTOR_COURSE(instructor_id, course_id)` and `STUDENT_INSTRUCTOR(student_id, instructor_id)`. Their common attribute `instructor_id` determines the first relation, so this decomposition is lossless under the stated FD.

### Candidate-key closure method

To test whether `X` is a superkey, compute `X+`, the closure of X: start with X, repeatedly add RHS attributes of any FD whose LHS is already included, and stop when no new attributes can be added. If `X+` contains all attributes of the relation, X is a superkey. A candidate key is a minimal superkey.

**Computed check from the accompanying Python program:** for `R(S,I,C)` with `I → C` and `SC → I`, both `SI` and `SC` close to `SIC`; `I+ = IC` and `S+ = S`. The program asserts these results.

::: {.callout .exam}
**7–8 mark answer — normalization up to BCNF**  
Define normalization and explain why it is used. Write the initial relation and candidate key. List the relevant functional dependencies. Show the insertion/update/deletion anomalies. Decompose step by step into 1NF, 2NF and 3NF, then state the BCNF condition and show a determinant that is not a superkey. Finish with the final relations and keys. Never jump directly to the final schema without showing dependencies.
:::

::: {.callout .mistake}
**Common mistake:** “BCNF means every non-key attribute depends on the key.” That is an incomplete description. BCNF requires every determinant of every nontrivial FD to be a superkey. Also, not every relation with composite keys has a 2NF violation; the FDs must demonstrate a partial dependency.
:::

## 16. Self-study: Aadhaar database design

Treat this as a **conceptual design and governance exercise**, not a claim about the exact internal Aadhaar production schema. A safe educational model would separate:

- identity reference and demographic attributes;
- enrolment/update events and provenance;
- authentication requests and outcomes;
- operator/service-provider metadata;
- audit events, retention metadata and access-control records.

The design discussion should cover minimal collection, purpose limitation, role-based access, encryption, auditability, data minimization, retention, availability and recovery. Do not invent an actual production schema, capacity number, security architecture or internal table design. Publicly documented facts and design proposals must be labelled separately.

---

# UNIT IV — Transactions, concurrency and recovery {#unit-iv}

## 17. Transaction concept, states and ACID

A **transaction** is a logical unit of work that moves a database from one valid state to another. It may contain several reads and writes. It should commit as a unit or be rolled back according to the system's failure model.

![Figure 4. Transaction state transitions](diagrams/transaction_states.svg){width=100%}

### ACID properties

| Property | Meaning | Bank-transfer example |
|---|---|---|
| Atomicity | All-or-nothing | Debit and credit both happen, or neither does |
| Consistency | Constraints remain satisfied across a committed transaction | Account balances must obey defined rules |
| Isolation | Concurrent transactions behave according to the selected isolation guarantees | Two transfers should not corrupt each other's updates |
| Durability | Committed effects survive the failures covered by the DBMS's durability design | A committed transfer is recoverable after a crash |

**Worked example:** transfer ₹750 from account 9001 (₹5,000) to account 9002 (₹2,000). After a successful transfer, balances are ₹4,250 and ₹2,750; total remains ₹7,000. The accompanying script computes and asserts the result. In a real database, use a transaction, verify that both account rows exist, reject insufficient funds, and commit only after both updates succeed.

```sql
-- NOT EXECUTED in this build environment; MySQL 8.4.13.1 LTS target.
START TRANSACTION;
SELECT account_id, balance
FROM bank_account
WHERE account_id IN (9001, 9002)
ORDER BY account_id
FOR UPDATE;
-- Verify both accounts exist and account 9001 has at least 750. Otherwise ROLLBACK.
UPDATE bank_account
SET balance = balance - 750
WHERE account_id = 9001 AND balance >= 750;
-- Verify ROW_COUNT() = 1 before continuing; otherwise ROLLBACK.
UPDATE bank_account
SET balance = balance + 750
WHERE account_id = 9002;
-- Verify ROW_COUNT() = 1; otherwise ROLLBACK.
COMMIT;
-- In application code, every failed check/error path must execute ROLLBACK.
```

This is a teaching pattern, not a complete production transfer procedure. Production code must handle row counts, error paths, concurrent requests, idempotency and authorization.

## 18. Schedules and serializability

A **schedule** is an ordering of operations from multiple transactions that preserves the order of operations within each individual transaction. A **serial schedule** runs one transaction completely before the next. A **nonserial schedule** interleaves operations.

| Notation | Operation |
|---|---|
| `R1(A)` | Transaction T1 reads item A |
| `W1(A)` | Transaction T1 writes item A |
| `C1` | T1 commits |
| `A1` | T1 aborts |

### Conflict serializability

Two operations conflict if they belong to different transactions, access the same data item, and at least one is a write: RW, WR or WW. Build a **precedence/serialization graph**: one node per transaction; add `Ti → Tj` when a conflicting operation of Ti appears before one of Tj. The schedule is conflict-serializable exactly when the graph is acyclic.

**Worked schedule:**

| Time | T1 | T2 | Conflict / edge |
|---:|---|---|---|
| 1 | `R(A)` | | |
| 2 | `W(A)` | | T1 before T2 on A → T1→T2 |
| 3 | | `R(A)` | |
| 4 | | `W(A)` | |
| 5 | | `R(B)` | |
| 6 | | `W(B)` | T2 before T1 on B → T2→T1 |
| 7 | `R(B)` | | |
| 8 | `W(B)` | | |

![Figure 5. Precedence graph with a cycle](diagrams/precedence_cycle.svg){width=52%}

The graph contains a cycle `T1 → T2 → T1`; therefore this schedule is **not conflict-serializable**. The Python checker constructs the edges and asserts cycle detection.

### View serializability

Two schedules are view-equivalent when they preserve (1) which transaction reads the initial value, (2) which write each read obtains its value from, and (3) the final writer of each data item. A schedule is view-serializable if it is view-equivalent to some serial schedule. View serializability is more general than conflict serializability; schedules with blind writes can be view-serializable without being conflict-serializable.

## 19. Recoverability and cascading aborts

If T2 reads a value written by T1, T2 has read a value produced by T1. The commit order matters.

| Schedule property | Rule |
|---|---|
| Recoverable | If T2 reads from T1, T2 commits only after T1 commits |
| Cascadeless | A transaction reads a value only after the writer has committed |
| Strict | A data item written by an uncommitted transaction cannot be read or overwritten by another transaction |
| Non-recoverable | A reader commits before the transaction whose uncommitted write it read |

Strict schedules are cascadeless, and cascadeless schedules are recoverable. The reverse implications do not generally hold.

**Example:** `W1(A), R2(A), C2, A1` is non-recoverable: T2 commits a value that depends on T1, then T1 aborts. In a cascadeless schedule, T2 would wait until T1 commits before reading A.

## 20. Concurrency control: locks, timestamps and deadlocks

Concurrency control aims to preserve correctness while transactions overlap.

### Lock-based control

- **Shared (S) lock:** permits reading; multiple transactions may hold compatible shared locks.
- **Exclusive (X) lock:** permits writing; conflicts with shared and exclusive locks held by others.
- **Two-phase locking (2PL):** growing phase obtains locks; shrinking phase releases locks. Basic 2PL guarantees conflict serializability.
- **Strict 2PL:** holds exclusive locks until commit/abort (often shared locks too in rigorous variants); simplifies recovery and avoids many dirty-read/dirty-write cases.

| Requested / held | S held | X held |
|---|---:|---:|
| S requested | Compatible | Not compatible |
| X requested | Not compatible | Not compatible |

### Timestamp-based control

Each transaction `T` receives a unique logical timestamp `TS(T)`. For each data item `X`, the basic timestamp-ordering protocol maintains `read_TS(X)` (largest timestamp of a transaction that has read X) and `write_TS(X)` (largest timestamp of a transaction that has written X).

| Operation | Basic timestamp-ordering test | Action |
|---|---|---|
| `read_T(X)` | If `TS(T) < write_TS(X)`, the read would violate timestamp order | Abort/restart T; otherwise allow the read and set `read_TS(X) = max(read_TS(X), TS(T))` |
| `write_T(X)` | If `TS(T) < read_TS(X)` or `TS(T) < write_TS(X)`, the write is too late in the order | Abort/restart T; otherwise allow the write and set `write_TS(X) = TS(T)` |

The **Thomas Write Rule** is a variant that can ignore an obsolete write when `TS(T) < write_TS(X)` rather than aborting it. Do not mix this optimization with the basic protocol. Timestamp ordering avoids deadlocks caused by waiting, but can cause transaction restarts.

### Deadlock

A deadlock is a cycle of transactions waiting for resources held by one another. In a wait-for graph, `Ti → Tj` means Ti is waiting for a lock held by Tj. A cycle indicates deadlock in the single-instance resource model commonly used for database lock reasoning.

![Figure 6. Wait-for graph showing deadlock](diagrams/wait_for_cycle.svg){width=65%}

**Handling approaches:** prevention (order resources or use timestamp schemes such as wait-die/wound-wait), avoidance (grant only if safe under the chosen model), detection (find cycles in wait-for graph), and recovery (choose a victim, roll it back, release locks, restart later). Systems often use timeout as an additional practical heuristic; a timeout alone is not a formal proof of deadlock.

## 21. Recovery: logging and shadow paging

Recovery restores database consistency after transaction, process or system failures.

### Log-based recovery and write-ahead logging

A log records transaction actions and enough information for recovery. A simplified update record may contain transaction ID, data item/page and before/after values. **Write-ahead logging (WAL)** requires the relevant log record to reach stable storage before the changed data page is written. At commit, the commit record must be durable according to the DBMS's commit protocol.

- **UNDO:** restore the before-image of an uncommitted update.
- **REDO:** reapply the after-image of a committed update that may not have reached a data page.
- **Checkpoint:** records a recovery boundary / state to limit how far recovery must scan; it does not mean every dirty page is necessarily flushed in every design.

| Log example | Interpretation |
|---|---|
| `<T1, start>` | T1 begins |
| `<T1, A, 5000, 4250>` | T1 changes A from 5000 to 4250 |
| `<T1, commit>` | T1 commits |

If the crash occurs before a durable commit, recovery may need to undo T1. If the commit record is durable, recovery must preserve its committed effects, redoing data-page updates if necessary.

### Shadow paging

Shadow paging keeps a stable page table (shadow) and a modified current page table. Updates write new page copies rather than overwriting the old pages. On commit, the system atomically switches the root/page-table pointer; on abort/crash before the switch, the old shadow remains the committed version.

| Log-based recovery | Shadow paging |
|---|---|
| Uses log records and UNDO/REDO | Uses copied pages and page-table switching |
| Supports fine-grained updates and established high-throughput designs | Conceptually simple commit point |
| Log management/checkpointing required | Copying/fragmentation and pointer-management overhead can be significant |

MySQL InnoDB's transaction/recovery design is log- and page-oriented; do not describe it as a simple shadow-paging system. InnoDB also combines multiversioning with locking. Its default isolation level is `REPEATABLE READ`, and it supports the four standard isolation levels described in its manual [R7].

## 22. Self-study: Jim Gray and why banks use transactions

Jim Gray's paper *The Transaction Concept: Virtues and Limitations* describes a transaction as a state transformation with atomicity, durability and consistency properties and discusses implementation approaches [R8].

A bank does not “trust a database” merely because it has ACID in a brochure. Reliability depends on correctly configured storage, write ordering, replication, recovery tests, monitoring, access controls, failover design, operational procedures and application-level idempotency. Transactions protect a defined unit of work; they do not eliminate all system or business failures.

---

# UNIT V — Distributed databases, NoSQL and MongoDB {#unit-v}

## 23. Distributed databases

A **distributed database** is a logically related collection of data distributed across networked sites, managed so that applications can access it under a defined system model.

| Potential advantage | Cost / challenge |
|---|---|
| Data can be placed near users | Replication lag and consistency choices |
| Scale-out capacity | Partitioning and coordination complexity |
| Availability through replicas | Failover and split-brain risks |
| Organizational/geographic autonomy | Cross-site transactions and governance |
| Parallel processing | Network latency, partial failure and operations burden |

### Distribution patterns

- **Fragmentation/partitioning:** divide a relation or collection into subsets (horizontal rows, vertical columns, or hybrid fragments).
- **Replication:** maintain copies at multiple sites. Replicas can improve availability/read locality but require consistency and conflict-handling rules.
- **Sharding:** distribute data among shards using a shard key or partition strategy.
- **Distributed query:** a query may need data from more than one site; data transfer and network cost influence planning.

## 24. CAP, data categories, NoSQL types and BASE

### CAP theorem: careful interpretation

![Figure 8. CAP trade-off during a network partition](diagrams/cap_partition.svg){width=96%}


CAP concerns a distributed service during a network partition:

- **Consistency (C):** in the formal CAP discussion, atomic/linearizable behavior for the service's operations; this is not the same as the C in ACID.
- **Availability (A):** every request to a non-failing node receives a response, subject to the formal model.
- **Partition tolerance (P):** the system continues operating despite communication loss/delay that separates nodes into partitions.

When a partition occurs, a distributed system cannot guarantee both linearizable consistency and availability for every request. Since partitions cannot be ruled out in real distributed networks, the design choice concerns how the system behaves during the partition. “Pick any two” is a mnemonic, not a complete description. Brewer introduced the conjecture in a 2000 PODC keynote; Gilbert and Lynch formalized the result [R9, R10].

**Worked scenario:** two sites hold replicas of an account record and lose communication. A balance-update service that must preserve one linearizable value may reject or delay operations that cannot be coordinated (consistency-oriented, sacrificing availability for those requests). A social-feed counter may accept local increments and reconcile later (availability-oriented, allowing temporary divergence). These are illustrative design choices, not claims about a named product.

**Do not confuse:** CAP consistency is a distributed-systems consistency guarantee; ACID consistency means transactions preserve database constraints. They are related ideas but different definitions.

### Data categories

| Data category | Description | Example |
|---|---|---|
| Structured | Fixed, explicitly modelled fields | relational table rows |
| Semi-structured | Flexible fields with tags/keys/metadata | JSON, XML documents |
| Unstructured | No fixed tabular schema | images, audio, free-form documents |

### NoSQL data models

| Type | Data model | Typical fit |
|---|---|---|
| Key–value | key → opaque or structured value | cache, session lookup |
| Document | JSON/BSON-like documents | flexible application records |
| Wide-column | partitioned rows and column families | high-scale distributed data |
| Graph | vertices and edges | relationship traversal |

NoSQL does not mean “no schema” or “no transactions”. It generally means a family of non-relational data models and design choices. Schemas still exist in application contracts, validation rules and query expectations.

### BASE versus ACID

| ACID | BASE (informal design vocabulary) |
|---|---|
| Atomicity, Consistency, Isolation, Durability | Basically Available, Soft state, Eventual consistency |
| Emphasizes transactional guarantees | Emphasizes availability and convergence in some distributed designs |
| Commonly associated with traditional transactional systems | Commonly associated with certain distributed NoSQL architectures |

This is not an absolute RDBMS-versus-NoSQL divide. MongoDB supports multi-document ACID transactions; document-level single-document writes are atomic, and multi-document transactions are available when needed [R11]. Schema design should still aim to keep related data together when that better fits the access pattern.

## 25. MongoDB: documents and CRUD

MongoDB stores BSON documents in collections. A database contains collections; a collection contains documents. A document has fields and values, including nested objects and arrays. The `_id` field uniquely identifies a document in its collection.

```javascript
// NOT EXECUTED in this build environment; MongoDB 8.0.41 / mongosh target.
const pilot = db.getSiblingDB("dbms_pilot");
// CREATE
pilot.students.insertOne({
   _id: 105,
   name: "Kavya Deshmukh",
   email: "kavya@example.edu",
   department: "Computer Engineering",
   joinYear: 2025
 });

// READ
pilot.students.find(
   { department: "Computer Engineering" },
   { _id: 1, name: 1, email: 1 }
 ).sort({ name: 1 });

// UPDATE
pilot.students.updateOne(
   { _id: 105 },
   { $set: { email: "kavya.d@example.edu" } }
 );

// DELETE - run only in a disposable practice database
 // pilot.students.deleteOne({ _id: 105 });
```

| CRUD | Typical mongosh method |
|---|---|
| Create | `insertOne`, `insertMany` |
| Read | `find`, `findOne` |
| Update | `updateOne`, `updateMany`, `replaceOne` |
| Delete | `deleteOne`, `deleteMany` |

**Important correction:** the legacy `db.collection.save()` helper appears in older material, but it is deprecated in `mongosh`. The official compatibility guide lists `insertOne`, `insertMany`, `updateOne`, `updateMany` and `findOneAndUpdate` as alternatives [R18]. Teach modern methods for current practice.

### Query and logical operators

| Operator | Meaning | Example |
|---|---|---|
| `$eq`, `$ne` | equal / not equal | `{ joinYear: { $ne: 2024 } }` |
| `$gt`, `$gte`, `$lt`, `$lte` | comparisons | `{ credits: { $gte: 4 } }` |
| `$in`, `$nin` | membership / not membership | `{ courseId: { $in: ["CS201", "CS202"] } }` |
| `$and`, `$or`, `$nor`, `$not` | logical composition | `{ $or: [{ grade: "A" }, { grade: "A+" }] }` |
| `$exists` | field is present | `{ grade: { $exists: true } }` |

## 26. MongoDB aggregation, indexing and MapReduce

### Aggregation pipeline

![Figure 9. MongoDB aggregation pipeline stages](diagrams/mongodb_pipeline.svg){width=96%}


An aggregation pipeline passes documents through ordered stages. Each stage transforms, filters, groups, sorts, joins or reshapes the documents. The result is not written back unless a write stage such as `$merge` or `$out` is used [R12].

```javascript
// NOT EXECUTED in this build environment; MongoDB 8.0.41 / mongosh target.
const pilot = db.getSiblingDB("dbms_pilot");
pilot.enrollments.aggregate([
  { $group: {
      _id: "$courseId",
      enrollmentCount: { $sum: 1 }
  }},
  { $sort: { _id: 1 } }
]);
```

| Stage | Purpose |
|---|---|
| `$match` | Filter documents; often place early |
| `$project` | Include, exclude or compute output fields |
| `$group` | Group by key and calculate accumulators |
| `$sort` | Sort output |
| `$limit` / `$skip` | Limit or paginate |
| `$unwind` | Turn array elements into individual pipeline documents |
| `$lookup` | Perform a left-outer-join-like collection lookup |
| `$count` | Count pipeline documents |
| `$merge` / `$out` | Write pipeline results to a collection |

### Indexing

Indexes help repeated predicates, sorts and some join-like lookups. MongoDB supports single-field, compound, multikey, text, geospatial and other index types. Compound-index field order matters; a compound index can support queries on its leading field prefixes [R13]. Indexes require disk/memory and increase write cost.

```javascript
// NOT EXECUTED in this build environment; MongoDB 8.0.41 / mongosh target.
const pilot = db.getSiblingDB("dbms_pilot");
pilot.enrollments.createIndex({ courseId: 1, term: 1 });
pilot.enrollments.find({ courseId: "CS201", term: "2026S" }).explain("executionStats");
```

### MapReduce — syllabus coverage with deprecation warning

MapReduce is a data-processing pattern: **map** emits key/value pairs, **reduce** combines values for each key, and an optional finalize step can post-process output. MongoDB still documents MapReduce syntax, but it has been deprecated since MongoDB 5.0; MongoDB recommends aggregation pipelines because they provide better performance and usability [R1].

```javascript
// NOT EXECUTED in this build environment; MongoDB 8.0.41 / mongosh target.
// Syllabus syntax example only; deprecated in MongoDB 5.0+.
const pilot = db.getSiblingDB("dbms_pilot");
const mapCourse = function () {
  emit(this.courseId, 1);
};
const reduceCount = function (key, values) {
  return Array.sum(values);
};

// In a disposable local database only:
// pilot.enrollments.mapReduce(mapCourse, reduceCount,
//                         { out: "course_count_mr" });
```

**Preferred equivalent:** use the `$group` aggregation pipeline above. For custom reduction logic, MongoDB documents aggregation operators such as `$accumulator` and `$function`; prefer built-in pipeline stages when they can express the requirement.

## 27. Self-study: WhatsApp, Instagram and Aadhaar

Use these as architecture reasoning exercises, not as assertions about confidential internal database designs.

| Application pattern | Data-modeling question | Concepts to discuss |
|---|---|---|
| Messaging (WhatsApp-like) | How to store conversations, participants, messages, delivery/read state? | append-heavy writes, partition key, indexes, retention, ordering |
| Social feed (Instagram-like) | How to model accounts, media, follows, reactions and feeds? | graph relationships, denormalized feed views, caching, fan-out |
| National identity platform (Aadhaar case study) | How to reason about identity, authentication requests and audit records? | privacy, authorization, security, availability, audit, retention |

Avoid claiming that a named company uses a particular DBMS or exact schema unless a reliable public primary source supports the claim. Separate observed facts, public statements and your proposed design.

::: {.callout .exam}
**7–8 mark answer — CAP and NoSQL**  
Define distributed database. Define C, A and P precisely. Explain the partition scenario and the C/A trade-off during a partition. State why “choose any two” is a simplification. Define NoSQL and compare key–value, document, wide-column and graph models. Finish by explaining that ACID transactions and NoSQL are not mutually exclusive.
:::

---

# PRACTICAL WORKBOOK — all ten assignments {#practical-workbook}

## 28. Ten practical assignments — procedure, queries and evidence

**Execution contract.** SQL examples target MySQL Community Server 8.4.13.1 with InnoDB. MongoDB examples target MongoDB 8.0.41 with `mongosh`. The build environment has no MySQL server/client or MongoDB server/shell, so these database statements are **NOT EXECUTED** here. The portable relational fixture is checked separately using Python's SQLite module; that check is not a substitute for MySQL execution. Follow each lab in a disposable local database and retain the actual terminal output in your journal.

### Lab 1 — ER design and normalization

**Aim:** Convert a written mini-domain into an ER/EER model, map it to relations, enforce keys and normalize the resulting schema.

**Procedure:**
1. List entity types and distinguish entity attributes from relationship attributes. For the running domain use `STUDENT`, `COURSE`, `INSTRUCTOR`, `DEPARTMENT` and `ENROLLMENT`.
2. State relationship cardinalities and participation. Student–Course is many-to-many; `ENROLLMENT` resolves it and carries `term` and `grade`.
3. Mark candidate keys, choose primary keys, and draw every foreign-key reference.
4. Convert the ER model to tables using the rules in Unit I. Put a composite key on `ENROLLMENT(student_id, course_id, term)`.
5. Write functional dependencies, identify insertion/update/deletion anomalies, and show decomposition to 3NF. Test BCNF separately; do not assume 3NF implies BCNF.
6. Compare the final table list to `examples/00_college_setup.sql`.

**Expected evidence:** labelled ERD; relational schema with PK/FK markings; functional-dependency set; candidate-key closures; 1NF→2NF→3NF/BCNF reasoning; lossless-join discussion. The ERD in Figure 1 is the reference example.

**Common error:** treating a many-to-many relationship as a direct foreign key on only one side. Use a bridge relation with both foreign keys.

**Viva:** Why can a relationship have attributes? What is a weak entity? What makes a relation decomposition lossless?

### Lab 2 — MySQL basics and data definition/manipulation

**Aim:** Create and inspect a database and practise safe DDL/DML.

**Procedure:**
1. Start a local MySQL 8.4 instance and connect as an appropriately privileged lab user.
2. Run `examples/00_college_setup.sql` once. Confirm the selected database with `SELECT DATABASE();`.
3. Inspect `SHOW TABLES;`, `DESCRIBE student;` and `SELECT * FROM student ORDER BY student_id;`.
4. Practise `CREATE`, `ALTER`, `INSERT`, `SELECT`, `UPDATE` and `DELETE` on a disposable table or an isolated test row.
5. Explain `DELETE` (row removal), `TRUNCATE` (remove all rows with DDL-like semantics), and `DROP` (remove the object). Keep destructive examples commented until understood.
6. Run `01_sql_lab_queries.sql` sequentially after setup.

**Expected evidence:** database/table list; `DESCRIBE` output; four seeded student rows; before/after output for one insert/update/delete; exact server version from `SELECT VERSION();`.

**Common error:** running the seed script in an unintended database or using `DROP` when only one row should be removed.

**Viva:** DDL vs DML? What does `AUTO_INCREMENT` do? Why select `DECIMAL` rather than binary floating point for currency?

### Lab 3 — Constraints and integrity

**Aim:** Demonstrate domain, entity and referential integrity.

**Procedure:**
1. Inspect `PRIMARY KEY`, `UNIQUE`, `NOT NULL`, `CHECK`, `DEFAULT` and `FOREIGN KEY` constraints in the supplied schema.
2. Insert a valid row into a disposable test table.
3. Attempt a duplicate primary key, duplicate email, out-of-range credit value and foreign key that does not exist. Execute each negative test independently so one failure does not stop later tests.
4. Observe the server rejecting each invalid row. Record SQLSTATE/error code and exact version; do not memorise an error number copied from a different release.
5. Compare `ON DELETE RESTRICT` and `ON DELETE CASCADE` using a disposable parent/child example.

**Expected evidence:** constraint definitions and valid/invalid test outcomes; explain which integrity rule each test exercises.

**Common error:** assuming `CHECK` is a substitute for `NOT NULL`; a nullable value can satisfy a check according to SQL's three-valued logic unless `NOT NULL` is also declared.

**Viva:** Difference between `UNIQUE` and `PRIMARY KEY`? What is a composite key? What happens when a parent row is referenced by a child?

### Lab 4 — SQL functions, operators and computations

**Aim:** Apply data types, expressions, functions and predicates to a real relation.

**Procedure:**
1. Run the operator examples in `01_sql_lab_queries.sql`: `LIKE`, `IN`, comparison, arithmetic and logical operators.
2. Add test queries using `BETWEEN`, `IS NULL`, `COALESCE`, `LOWER`, `UPPER`, `ROUND` and date functions appropriate to the column type.
3. Compare `COUNT(*)` with `COUNT(grade)` when a grade is NULL.
4. Verify precedence with parentheses; write one equivalent query using explicit parentheses.
5. Explain why `NOT IN` can behave unexpectedly when its subquery returns NULL; compare with `NOT EXISTS`.

**Expected evidence:** query text and copied output; a note describing NULL semantics; one expression with a hand-calculated result checked against the returned value.

**Common error:** comparing NULL using `= NULL`. Use `IS NULL` / `IS NOT NULL`.

**Viva:** What is three-valued logic? Difference between `WHERE col = NULL` and `WHERE col IS NULL`? What does `COALESCE` return?

### Lab 5 — GROUP BY, HAVING and views

**Aim:** Summarise rows, filter groups and create a reusable logical view.

**Procedure:**
1. Count enrollments by `course_id` using `GROUP BY`.
2. Use `HAVING COUNT(*) >= 2` to retain only groups with at least two rows.
3. Use correlated `EXISTS` to list students with enrollments; use `NOT EXISTS` for those without.
4. Create `v_student_basic` from one base table and query it.
5. Explain view updatability. A simple one-table view may be updatable when MySQL's restrictions are met; aggregate, grouping, set-operation and some join views are not. Indexes are created on underlying tables, not directly on a view.
6. Compare base-table and view query results for the same selected columns.

**Expected evidence:** grouped counts (CS201=3, CS202=1, EC201=1 in the supplied fixture), `EXISTS` output, view definition and query output.

**Common error:** putting aggregate predicates in `WHERE` rather than `HAVING`.

**Viva:** Difference between `WHERE` and `HAVING`? What is a correlated subquery? Does a view necessarily store a separate copy of rows?

### Lab 6 — Subqueries, joins and set operations

**Aim:** Combine related relations and compare result-set operators.

**Procedure:**
1. Join `ENROLLMENT` to `STUDENT` and `COURSE` using their key relationships.
2. Compare `INNER JOIN` and `LEFT JOIN`; identify rows retained when the right-side match is missing.
3. Project one compatible column from two SELECT statements and test `UNION`, `INTERSECT` and `EXCEPT` supported by the target MySQL release.
4. Remove duplicates deliberately with `UNION`; then use `UNION ALL` and explain the difference.
5. Ensure paired SELECT statements have the same number of columns and compatible data types.

**Expected evidence:** joined enrollment detail; left-join output; set-operation result; row-count comparison.

**Common error:** forgetting that a join condition is required, thereby creating a Cartesian product; or using incompatible projections in set operations.

**Viva:** Natural join vs equijoin? Does `UNION` preserve duplicates? What is a Cartesian product?

### Lab 7 — Nested, scalar and correlated queries

**Aim:** Express multi-stage conditions using subqueries.

**Procedure:**
1. Find courses whose credit value exceeds the scalar average of all courses.
2. Find students with at least one enrollment using `EXISTS`.
3. Find students with no enrollment using `NOT EXISTS`.
4. Write a correlated subquery that compares each course's count to a condition based on its department.
5. Compare a join solution with a subquery solution; explain which is clearer, not claim one syntax is always faster.
6. Use `EXPLAIN` on a representative query and identify the access type/key where available.

**Expected evidence:** scalar, multi-row and correlated query text; outputs; an `EXPLAIN` screenshot or copied plan with brief interpretation.

**Common error:** using `=` with a subquery that can return multiple rows. Use `IN`, `ANY`/`ALL` where semantically correct, or rewrite the query.

**Viva:** Scalar vs table subquery? What makes a subquery correlated? What does `EXISTS` evaluate?

### Lab 8 — MongoDB CRUD

**Aim:** Work with databases, collections and BSON documents using `mongosh`.

**Procedure:**
1. Start MongoDB 8.0 and run `examples/02_mongodb_setup.js` to create the `dbms_pilot` sample collections.
2. Use `find()` and `findOne()` with filter and projection; sort the result.
3. Insert a new student document using `insertOne()` with a unique `_id`.
4. Update it with `$set` and inspect the `matchedCount` / `modifiedCount` result.
5. Delete only the lab row, not the seeded dataset; record `deletedCount`.
6. Try `$and`, `$or`, `$in`, `$gte` and `$exists` filters.

**Expected evidence:** `countDocuments()` totals (4 students, 3 courses, 5 enrollments after setup); one CRUD output for each operation; example document in JSON-like Extended JSON notation.

**Common error:** treating a collection as a relational table with enforced fixed columns. MongoDB documents in a collection may differ in shape unless schema validation is configured. Do not use deprecated `db.collection.save()` for new code.

**Viva:** What is BSON? What is `_id`? `insertOne()` vs `updateOne()`? What does `matchedCount` mean?

### Lab 9 — MongoDB aggregation and indexing

**Aim:** Summarise document collections through aggregation stages and inspect indexes.

**Procedure:**
1. Run a `$group` pipeline to count enrollments by `courseId`.
2. Extend it with `$match`, `$sort` and `$project`.
3. Use `$lookup` to combine an enrollment with its student/course document; inspect the output shape.
4. Create a compound index on `{courseId: 1, term: 1}` and inspect `getIndexes()`.
5. Run `explain("executionStats")` for a query that filters on those fields. Compare plans before and after index creation on a non-trivial dataset; a tiny fixture may not demonstrate a speed benefit.

**Expected evidence:** aggregation pipeline, sample grouped documents, index definition and explain plan; explain that indexes improve selected reads but consume storage and add write work.

**Common error:** assuming an index always improves every query. The query planner can correctly choose a collection scan for a small collection or an unselective predicate.

**Viva:** What does `$group` do? What is a compound index? What is the difference between `totalDocsExamined` and `nReturned`?

### Lab 10 — MapReduce and aggregation comparison

**Aim:** Understand the MapReduce processing model while implementing the same group-count problem with a modern aggregation pipeline.

**Procedure:**
1. Identify MapReduce's `map` function, emitted key/value pairs and `reduce` function.
2. Trace one sample: `CS201` emits `1` three times; reduce sums the values to `3`.
3. Read the syllabus MapReduce example in `examples/03_mongodb_lab_queries.js`. The call is retained as a commented historical/compatibility example because MapReduce has been deprecated since MongoDB 5.0.
4. Run the aggregation equivalent using `$group` and `$sum` on MongoDB 8.0.
5. Compare the input, intermediate key/value grouping, final output, operational status and recommendation.

**Expected evidence:** hand-traced map/reduce table; aggregation result; deprecation note and source citation. Do not claim the MapReduce command executed if it was not run.

**Common error:** presenting MapReduce as the recommended current MongoDB API. For new MongoDB work, prefer aggregation pipelines.

**Viva:** What does `emit(key,value)` do? Why must reduce be compatible with repeated reduction? What replaced most MapReduce use cases in MongoDB?

### Practical script map and clean setup

| File | Purpose | Status in this build |
|---|---|---|
| `examples/00_college_setup.sql` | Creates relational schema and seed data | Not run on MySQL; portable fixture checked independently |
| `examples/01_sql_lab_queries.sql` | Labs 2–7 SQL query bank | Not run on MySQL |
| `examples/02_mongodb_setup.js` | Creates MongoDB collections and seed documents | JavaScript syntax checked; not run on MongoDB |
| `examples/03_mongodb_lab_queries.js` | CRUD, operators, aggregation, index and MapReduce note | JavaScript syntax checked; not run on MongoDB |
| `examples/verify_reference.py` | Functional dependency, schedule and fixture assertions | Executed; passed |
| `examples/verify_sqlite_portable.py` | Independent portable SQL checks using Python SQLite | Executed; labelled SQLite only |

**Safe sequence:** create an isolated test database → run setup once → run non-destructive queries → perform negative-constraint tests separately → use disposable rows for updates/deletes → preserve terminal outputs. Do not run `TRUNCATE`/`DROP` against a database containing needed work.

## 29. Model long answers (7–8 marks)

These are complete, concise answer models. In the examination, reproduce the labelled figure or table, adapt the example to the exact wording, and keep terminology consistent. The university's detailed marking rubric was not supplied, so no mark-by-mark allocation is claimed.

### Q1. Explain the three-schema architecture and data independence.

**Definition.** The three-schema architecture separates a database description into external, conceptual and internal levels. It reduces the effect that changes at one level have on users and applications.

**Diagram.** Draw the flow: multiple **external views** ↔ external–conceptual mappings ↔ one **conceptual schema** ↔ conceptual–internal mapping ↔ **internal schema** ↔ physical storage. Label the three levels and both mappings. The labelled diagram in Section 1 can be reproduced.

**Explanation.** The external level describes the data needed by a user or application. The conceptual level describes the complete logical structure, entities, relationships and constraints. The internal level describes files, pages, indexes and access paths. **Physical data independence** means storage structures can change without changing the conceptual schema. **Logical data independence** means the conceptual schema can change while required external views remain stable; this is generally harder to achieve.

**Example.** Adding a B-tree index on `STUDENT(dept_id)` is normally a physical change. Adding a mandatory attribute to `STUDENT` is a logical change and may require view or application updates.

**Conclusion.** The architecture provides abstraction, supports multiple user views and limits application dependence on storage details.

### Q2. Explain ER-to-relational mapping.

**Definition.** ER-to-relational mapping converts a conceptual entity–relationship design into relations (tables), attributes, primary keys and foreign keys that can be implemented in a relational DBMS.

**Mapping rules.** Map each strong entity to a relation and choose its key as the primary key. Store components of composite attributes as separate columns. Map a multivalued attribute to a new relation containing the owner key and the attribute value. For a 1:N relationship, place the primary key of the 1-side as a foreign key on the N-side. For a 1:1 relationship, place a foreign key on one side—often the total-participation side—and enforce uniqueness as required. For an M:N relationship, create a bridge relation containing the keys of both entities and any relationship attributes. For a weak entity, include its owner's key and combine it with the weak entity's partial key.

**Example.** `STUDENT` and `COURSE` have an M:N relationship. Convert it to `ENROLLMENT(student_id, course_id, term, grade)`, where the first two identifiers are foreign keys and `(student_id, course_id, term)` is the composite primary key. `grade` belongs to the enrollment relationship.

**Conclusion.** Correct mapping preserves entity identity, relationship cardinality and integrity constraints in the relational schema.

### Q3. Explain SQL joins and aggregate queries.

**Definition.** A join combines rows from relations using a related-column condition. An aggregate function computes a summary over a set of rows or a group of rows.

**Join comparison.** An `INNER JOIN` returns matching row pairs. A `LEFT JOIN` returns every row from the left relation and fills right-side columns with `NULL` when no match exists. A join predicate must express the intended key relationship; otherwise, the result may contain accidental Cartesian multiplication.

**Example — join:**

```sql
-- NOT EXECUTED in this build environment; MySQL 8.4.13.1 LTS target.
SELECT s.full_name, c.title, e.grade
FROM enrollment AS e
JOIN student AS s ON s.student_id = e.student_id
JOIN course AS c ON c.course_id = e.course_id;
```

**Example — grouping:**

```sql
-- NOT EXECUTED in this build environment; MySQL 8.4.13.1 LTS target.
SELECT course_id, COUNT(*) AS enrolled
FROM enrollment
GROUP BY course_id
HAVING COUNT(*) >= 2;
```

`WHERE` filters individual rows before grouping; `HAVING` filters groups after aggregation. `COUNT(*)` counts rows, whereas `COUNT(column)` excludes rows where that column is `NULL`.

**Conclusion.** Joins retrieve related facts across tables, while `GROUP BY` and aggregate functions summarize them for reports and analysis.

### Q4. Explain normalization up to BCNF.

**Definition.** Normalization organizes relations to reduce avoidable redundancy and insertion, update and deletion anomalies. Functional dependencies (FDs) express rules such as `student_id → student_name`.

**Worked outline.** Start with `REGISTRATION_FLAT(student_id, student_name, dept_id, dept_name, course_id, course_title, instructor_id, instructor_name, term, grade)`. Under the stated business rules, the candidate key is `(student_id, course_id, term)`. Repeating student, department, course and instructor facts causes anomalies. In **1NF**, attribute positions contain single atomic values and no repeating groups. In **2NF**, every non-prime attribute is fully dependent on every candidate key; remove partial dependencies such as student facts depending only on `student_id` and course facts depending only on `course_id`. In **3NF**, for every nontrivial FD `X → A`, `X` is a superkey or `A` is prime; separate transitive department and instructor facts. In **BCNF**, every determinant of every nontrivial FD must be a superkey.

**Result.** A suitable decomposition is `STUDENT`, `DEPARTMENT`, `INSTRUCTOR`, `COURSE` and `ENROLLMENT`, each with defined primary and foreign keys. Check losslessness and dependency preservation rather than assuming every decomposition has both.

**Conclusion.** Normalization is justified by the FDs and candidate keys, not by splitting tables arbitrarily. Show the initial relation, anomalies, FDs, decomposition and final relations in the answer.

### Q5. Explain conflict serializability with a precedence graph.

**Definition.** A schedule is an ordering of operations from concurrent transactions that preserves the order within each transaction. Two operations conflict when they belong to different transactions, access the same item and at least one operation is a write.

**Method.** Create one graph node per transaction. For each conflicting pair, draw an edge from the transaction whose operation occurs first to the transaction whose operation occurs later. The schedule is conflict-serializable if and only if this precedence graph is acyclic. A topological ordering of an acyclic graph gives an equivalent serial order.

**Example.** Suppose `T1` writes `A` before `T2` reads `A`, producing `T1 → T2`. Suppose `T2` writes `B` before `T1` reads `B`, producing `T2 → T1`. The graph contains a cycle `T1 → T2 → T1`, so the schedule is not conflict-serializable.

**Conclusion.** The graph test gives a systematic way to decide conflict serializability. Do not confuse a cycle with a proof that every possible serializability notion fails; view serializability is more general.

### Q6. Explain ACID and recovery techniques.

**Definition.** A transaction is a logical unit of database work. ACID describes four properties expected of reliable transactions: **Atomicity** (all-or-nothing), **Consistency** (preserve defined constraints), **Isolation** (concurrent execution follows the selected isolation guarantees) and **Durability** (committed effects survive covered failures).

**Example.** Transfer ₹750 from account 9001 (₹5,000) to account 9002 (₹2,000). A correct transaction debits one account and credits the other; if either required update fails, it rolls back. A successful transfer leaves ₹4,250 and ₹2,750, preserving the total ₹7,000.

**Recovery.** A log records transaction actions. Under write-ahead logging, the relevant log record must reach stable storage before the changed data page is written. Recovery may **UNDO** effects of incomplete transactions and **REDO** committed effects not yet reflected in data pages. Shadow paging instead updates copied pages and commits by atomically switching the page-table root.

**Conclusion.** Transactions coordinate concurrent changes; recovery mechanisms restore the database after failures. ACID is delivered through database mechanisms and correct application logic, not by the acronym alone.

### Q7. Explain CAP theorem and NoSQL data models.

**Definition.** CAP describes a limitation in distributed systems during a network partition. **Consistency** in CAP means linearizable/atomic behavior for operations; **availability** means each request to a non-failing node receives a response; **partition tolerance** means operation despite communication loss between parts of the system.

**Explanation.** When a partition occurs, a distributed service cannot guarantee both CAP consistency and availability for every request. It must decide whether to reject/delay some requests to preserve a single consistent view, or respond in a way that may temporarily expose divergent values. “Choose any two” is only a mnemonic; the trade-off is specifically about behavior during a partition.

**NoSQL models.** Key–value stores map a key to a value; document stores use document-shaped records; wide-column stores organize partitioned rows into column families; graph databases represent vertices and edges. **BASE**—Basically Available, Soft state, Eventual consistency—is informal vocabulary often associated with eventually consistent distributed designs; it is not a universal property of all NoSQL products. Some NoSQL systems support ACID transactions.

**Conclusion.** Select a data model from access patterns, consistency needs, failure assumptions and operational costs—not from a blanket claim that SQL or NoSQL is always superior.

### Q8. Explain MongoDB CRUD and aggregation.

**Definition.** MongoDB is a document database. A database contains collections, and collections contain BSON documents. CRUD means create, read, update and delete.

**Syntax example:**

```javascript
// NOT EXECUTED in this build environment; MongoDB 8.0.41 / mongosh target.
const pilot = db.getSiblingDB("dbms_pilot");

// Create
pilot.students.insertOne({ _id: 105, name: "Kavya Deshmukh", joinYear: 2025 });

// Read
pilot.students.find({ joinYear: { $gte: 2025 } });

// Update
pilot.students.updateOne({ _id: 105 }, { $set: { joinYear: 2026 } });

// Delete (use only in a disposable lab database)
pilot.students.deleteOne({ _id: 105 });
```

An aggregation pipeline passes documents through ordered stages. `$match` filters, `$group` aggregates, `$sort` orders and `$project` reshapes fields. For example, grouping `enrollments` by `courseId` and summing `1` calculates enrolment counts. An index can improve suitable filters and sorts but consumes storage and adds write overhead. MapReduce remains in the syllabus for syntax coverage, but MongoDB deprecated it starting in version 5.0 and recommends aggregation pipelines [R1].

**Conclusion.** Use modern CRUD methods and aggregation for current practice; learn MapReduce as a syllabus concept with its deprecation clearly noted.

## 30. Common mistakes and troubleshooting

| Symptom / mistake | Cause | Correction |
|---|---|---|
| Duplicate student facts across course rows | M:N relationship stored in one flat table | Create `ENROLLMENT` bridge relation |
| Foreign-key insert fails | Parent key is missing, type/engine mismatch, or key not indexed appropriately | Insert parent first; inspect FK definitions and matching types |
| `Unknown column` | Typo, wrong table alias or schema | Qualify with table alias; inspect `DESCRIBE` |
| Aggregate in `WHERE` rejected | Aggregates operate after grouping | Move aggregate condition to `HAVING` |
| Join returns too many rows | Missing or incomplete join predicate | Join on the full key; check cardinality |
| `NOT IN` unexpectedly returns no rows | Subquery includes `NULL` | Use `NOT EXISTS` or exclude NULL explicitly |
| View cannot be updated | View definition violates updatability restrictions | Update base table or redesign simple view; check MySQL view rules |
| Index does not improve query | Low selectivity, wrong leading column, small table, stale stats, or query shape | Inspect `EXPLAIN`; measure before/after |
| Deadlock | Transactions acquire locks in conflicting orders | Keep transactions short, use consistent lock order, retry victim transactions safely |
| Dirty / inconsistent result | Isolation and transaction logic misunderstood | Identify read/write dependencies and selected isolation level |
| MongoDB update changes no row | Filter matched nothing | Check filter and `matchedCount` / `modifiedCount` |
| Aggregation output unexpected | Wrong field path or stage order | Inspect each stage; validate `$group` key and accumulator |
| MapReduce unavailable / discouraged | Deprecated or unsupported deployment context | Use aggregation pipeline; check server/deployment compatibility |

## 31. One-page revision tables

### Core vocabulary

| Term | Recall definition |
|---|---|
| DBMS | Software that defines, stores, retrieves and controls databases |
| Schema | Database structure/definition |
| Instance | Data contents at a particular time |
| Primary key | Selected candidate key; unique and not null |
| Foreign key | Attribute(s) referencing a parent key |
| Functional dependency | X determines Y if equal X-values imply equal Y-values in every valid relation instance |
| Normalization | Decomposition/design process to reduce redundancy and anomalies |
| Transaction | Logical unit of work |
| Schedule | Interleaving/order of transaction operations |
| Conflict serializable | Precedence graph is acyclic |
| Deadlock | Circular wait among transactions/resources |
| WAL | Log reaches stable storage before corresponding data-page write |
| CAP | Consistency/availability trade-off during a network partition |
| Document DB | Database storing document-shaped records, commonly BSON/JSON-like |

### SQL query order and transaction keywords

| Topic | Recall |
|---|---|
| Query filters | `WHERE` before grouping; `HAVING` after grouping |
| Grouping | Every selected nonaggregated expression must be valid under the SQL mode/grouping rules |
| Joins | INNER = matching; LEFT = all left plus matches |
| Set operators | UNION = either; INTERSECT = common; EXCEPT = first minus second |
| Transaction success | `COMMIT` |
| Transaction abort | `ROLLBACK` |
| Savepoint | Named point for partial rollback |
| ACID | Atomicity, consistency, isolation, durability |

### Normal forms

| Form | Test |
|---|---|
| 1NF | Atomic values; no repeating groups |
| 2NF | 1NF + no partial dependency of a non-prime attribute on a proper subset of a candidate key |
| 3NF | For each nontrivial FD X→A: X superkey or A prime |
| BCNF | For every nontrivial FD X→Y, X is a superkey |

## Verification results {#verification}

The following output is the actual output from `examples/verify_reference.py`, executed with Python 3.13.5 in the build environment. It verifies the small deterministic examples only; it is not the output of MySQL or MongoDB.

```text
Fixture integrity: PASS (4 students, 3 courses, 5 enrollments)
Enrollment counts by course: {'CS201': 3, 'CS202': 1, 'EC201': 1}
FD closures: key(S,I)=S,I,C; key(S,C)=S,C,I; I+=I,C
Precedence edges: [(1, 2), (2, 1)] -> cycle detected -> NOT conflict-serializable
Transfer check: source=4250, destination=2750, total=7000
All assertions: PASS
```

The separate portable SQLite verification (`examples/verify_sqlite_portable.py`) was also executed. This tests only portable relational query semantics using Python 3.13.5's SQLite library; it does **not** establish MySQL 8.4 compatibility.

```text
SQLite portable-query cross-check: PASS
Fixture counts: {'students': 4, 'courses': 3, 'enrollments': 5}
GROUP BY counts: {'CS201': 3, 'CS202': 1, 'EC201': 1}
HAVING count >= 2: [('CS201', 3)]
INNER JOIN rows: 5; LEFT JOIN rows: 5
EXISTS students: [101, 102, 103, 104]; NOT EXISTS students: []
UNION CS201 ∪ CS202 student IDs: [101, 102, 104]
Courses above average credits: ['CS201', 'CS202']
Simple view row count: 4
All SQLite assertions: PASS
```

Node.js `--check` succeeded for both MongoDB `.js` files. That validates JavaScript syntax only; it does not run a MongoDB command.

## Changelog

| Version / date | Change |
|---|---|
| 2.0 · 21 Dec 2026 | Rebuilt using the educational-PDF skill: expanded all ten practicals into procedures, evidence, common errors and viva prompts; added normalization/CAP/aggregation diagrams; expanded model answers; added SQLite portability checks and a per-item coverage matrix. Preserved explicit MySQL/MongoDB non-execution status. Previous pilot corrections remain: organized all five units and ten labs; added college-registration schema, diagrams, exam answer structures and setup files; corrected MySQL view/index wording; included MySQL 8.4 set operators; replaced legacy MongoDB `save()` with modern CRUD methods; documented MapReduce deprecation; clarified CAP terminology; added executable Python checks. |

## Discrepancy and limitations register

| Item | Status / handling |
|---|---|
| Syllabus / assessment scope | Original PCCOE PDF was not uploaded; this guide uses the supplied transcription and DBMS prompt. One summary table says `PR 50`; the detailed prompt says `OR 50`; guide follows `OR 50` pending primary-source confirmation. No official question-weighting rubric was supplied. |
| Database-engine execution | Targets: MySQL 8.4.13.1 and MongoDB 8.0.41. The MySQL and MongoDB scripts were **NOT EXECUTED** because server/client binaries were unavailable. SQLite portable subset ran separately. |
| Python verification / visual QA | Python 3.13.5 checks deterministic fixture integrity, selected FD closures, precedence-cycle detection, transfer arithmetic, and a portable SQLite query subset—not MySQL/MongoDB engines. PDF pages individually rendered and inspected; text, links, bookmarks and layout warnings checked. |
| Case-study scope | Aadhaar, WhatsApp and Instagram are conceptual exercises; no claims are made about private production schemas. |

## References — sources actually used

**Official version and product documentation**

- [R1] MongoDB, *Map-Reduce, Database Manual v8.0* — deprecation since MongoDB 5.0 and aggregation-pipeline alternative. <https://www.mongodb.com/docs/v8.0/core/map-reduce/>
- [R2] Oracle, *MySQL 8.4 Reference Manual: Set Operations with UNION, INTERSECT, and EXCEPT*. <https://dev.mysql.com/doc/refman/8.4/en/set-operations.html>
- [R3] Oracle, *MySQL 8.4 Reference Manual: FOREIGN KEY Constraints*. <https://dev.mysql.com/doc/refman/8.4/en/create-table-foreign-keys.html>
- [R4] Oracle, *MySQL 8.4 Reference Manual: Updatable and Insertable Views*. <https://dev.mysql.com/doc/refman/8.4/en/view-updatability.html>
- [R5] E. F. Codd, *A Relational Model of Data for Large Shared Data Banks*, Communications of the ACM, 13(6), June 1970; IBM research record. <https://research.ibm.com/publications/a-relational-model-of-data-for-large-shared-data-banks>
- [R6] Oracle, *MySQL 8.4 Reference Manual: EXPLAIN Statement*. <https://dev.mysql.com/doc/refman/8.4/en/explain.html>
- [R7] Oracle, *MySQL 8.4 Reference Manual: InnoDB Transaction Isolation Levels*. <https://dev.mysql.com/doc/refman/8.4/en/innodb-transaction-isolation-levels.html>
- [R8] Jim Gray, *The Transaction Concept: Virtues and Limitations* (1981). <https://web.stanford.edu/class/archive/cs/cs240/cs240.1036/readings/Gray81.pdf>
- [R9] Eric A. Brewer, *Towards Robust Distributed Systems*, PODC 2000 invited talk. <https://www.podc.org/podc2000/brewer.html>
- [R10] Seth Gilbert and Nancy Lynch, *Brewer's Conjecture and the Feasibility of Consistent, Available, Partition-Tolerant Web Services*, SIGACT News 33(2), 2002. <https://doi.org/10.1145/564585.564601>
- [R11] MongoDB, *Transactions, Database Manual*. <https://www.mongodb.com/docs/manual/core/transactions/>
- [R12] MongoDB, *Aggregation Pipeline, Database Manual v8.0*. <https://www.mongodb.com/docs/v8.0/core/aggregation-pipeline/>
- [R13] MongoDB, *Compound Indexes, Database Manual v8.0*. <https://www.mongodb.com/docs/v8.0/core/indexes/index-types/index-compound/>
- [R14] Oracle, *MySQL 8.4 Release Notes: Changes in MySQL 8.4.13.1 (2026-11-24)* — exact update release and security patch notes. <https://dev.mysql.com/doc/relnotes/mysql/8.4/en/news-8-4-13-1.html>
- [R15] MongoDB, *Release Notes for MongoDB 8.0* — lists MongoDB 8.0.41 as the 8.0-series patch release on 16 December 2026. <https://www.mongodb.com/docs/manual/release-notes/8.0/>
- [R16] E. F. Codd, “Is Your DBMS Really Relational?”, *Computerworld*, 14 October 1985; archived original issue. <https://archive.org/details/sim_computerworld_1985-10-14_19_41>
- [R17] E. F. Codd, “Does Your DBMS Run by the Rules?”, *Computerworld*, 21 October 1985; archived original issue. <https://archive.org/details/sim_computerworld_1985-10-21_19_42>
- [R18] MongoDB, *Compatibility Changes with Legacy mongo Shell* — `db.collection.save()` is deprecated in `mongosh`; lists modern alternatives. <https://www.mongodb.com/docs/mongodb-shell/reference/compatibility/>
- [R19] Oracle, *MySQL Releases: Innovation and LTS* — explains four-part versioning from 8.4.13; the final component identifies a separately delivered update. <https://dev.mysql.com/doc/refman/8.4/en/mysql-releases.html>

