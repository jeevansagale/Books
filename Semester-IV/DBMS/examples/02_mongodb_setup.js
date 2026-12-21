// DBMS Pilot - MongoDB sample data
// Documentation target: MongoDB 8.0.41 Community Server / mongosh.
// NOT EXECUTED: mongod and mongosh are not installed in the build environment.
// Idempotent seed: $setOnInsert avoids overwriting changes on re-run.
const pilot = db.getSiblingDB("dbms_pilot");

[
  { _id: 101, name: "Aditi Shah", email: "aditi@example.edu", department: "Computer Engineering", joinYear: 2025 },
  { _id: 102, name: "Rohan Patil", email: "rohan@example.edu", department: "Computer Engineering", joinYear: 2025 },
  { _id: 103, name: "Meera Iyer", email: "meera@example.edu", department: "Electronics and Telecommunication", joinYear: 2025 },
  { _id: 104, name: "Arjun Rao", email: "arjun@example.edu", department: "Computer Engineering", joinYear: 2025 }
].forEach(doc => pilot.students.updateOne({ _id: doc._id }, { $setOnInsert: doc }, { upsert: true }));

[
  { _id: "CS201", title: "Database Systems", credits: 4, department: "Computer Engineering", instructor: "Dr Rao" },
  { _id: "CS202", title: "Design and Analysis of Algorithms", credits: 4, department: "Computer Engineering", instructor: "Dr Rao" },
  { _id: "EC201", title: "Digital Systems", credits: 3, department: "Electronics and Telecommunication", instructor: "Prof Nair" }
].forEach(doc => pilot.courses.updateOne({ _id: doc._id }, { $setOnInsert: doc }, { upsert: true }));

[
  { _id: "101-CS201-2026S", studentId: 101, courseId: "CS201", term: "2026S", grade: "A" },
  { _id: "101-CS202-2026S", studentId: 101, courseId: "CS202", term: "2026S", grade: "B" },
  { _id: "102-CS201-2026S", studentId: 102, courseId: "CS201", term: "2026S", grade: "A" },
  { _id: "103-EC201-2026S", studentId: 103, courseId: "EC201", term: "2026S", grade: "A" },
  { _id: "104-CS201-2026S", studentId: 104, courseId: "CS201", term: "2026S", grade: "B" }
].forEach(doc => pilot.enrollments.updateOne({ _id: doc._id }, { $setOnInsert: doc }, { upsert: true }));

print("Seed complete. Students:", pilot.students.countDocuments({}));
print("Courses:", pilot.courses.countDocuments({}));
print("Enrollments:", pilot.enrollments.countDocuments({}));
