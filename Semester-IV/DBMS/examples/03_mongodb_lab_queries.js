// DBMS Pilot - MongoDB CRUD, operators, aggregation, indexes and MapReduce.
// Documentation target: MongoDB 8.0.41; mongosh syntax.
// NOT EXECUTED: MongoDB server and mongosh are unavailable in the build environment.
const pilot = db.getSiblingDB("dbms_pilot");

// CREATE
pilot.students.insertOne({
  _id: 105, name: "Kavya Deshmukh", email: "kavya@example.edu",
  department: "Computer Engineering", joinYear: 2025
});

// READ: filter + projection + sort
pilot.students.find(
  { department: "Computer Engineering", joinYear: { $gte: 2025 } },
  { _id: 1, name: 1, email: 1 }
).sort({ name: 1 });

// Logical operators
pilot.students.find({
  $and: [
    { department: "Computer Engineering" },
    { $or: [{ joinYear: 2024 }, { joinYear: 2025 }] }
  ]
});

// UPDATE: one matching document
pilot.students.updateOne(
  { _id: 105 },
  { $set: { email: "kavya.d@example.edu" }, $currentDate: { updatedAt: true } }
);

// DELETE: intentionally commented; uncomment only in a disposable practice database.
// pilot.students.deleteOne({ _id: 105 });

// Aggregation: count enrolments per course.
pilot.enrollments.aggregate([
  { $group: { _id: "$courseId", enrollmentCount: { $sum: 1 } } },
  { $sort: { _id: 1 } }
]);

// Index: supports frequent filtering by courseId and term.
pilot.enrollments.createIndex({ courseId: 1, term: 1 });
pilot.enrollments.getIndexes();

// MapReduce: syllabus coverage only. Deprecated since MongoDB 5.0.
// Prefer the aggregation pipeline above for new work.
/*
const mapCourse = function () { emit(this.courseId, 1); };
const reduceCount = function (key, values) { return Array.sum(values); };
pilot.enrollments.mapReduce(mapCourse, reduceCount, { out: "course_count_mr" });
*/
