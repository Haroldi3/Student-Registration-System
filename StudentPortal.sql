USE studentPortal;

DROP TABLE IF EXISTS Schedule;
DROP TABLE IF EXISTS Enrolment;
DROP TABLE IF EXISTS Course;
DROP TABLE IF EXISTS Department;
DROP TABLE IF EXISTS Professor;
DROP TABLE IF EXISTS Student;

-- Student table
CREATE TABLE Student (
  StudentID INT PRIMARY KEY,
  FirstName VARCHAR(50),
  LastName VARCHAR(50),
  Address VARCHAR(100),
  PhoneNumber VARCHAR(20),
  Email VARCHAR(50),
  DateOfBirth DATE
);

-- Professor table
CREATE TABLE Professor (
  ProfessorID INT PRIMARY KEY,
  FirstName VARCHAR(50),
  LastName VARCHAR(50),
  Address VARCHAR(100),
  PhoneNumber VARCHAR(20),
  Email VARCHAR(50)
);

-- Department table
CREATE TABLE Department (
  DepartmentID INT PRIMARY KEY,
  DepartmentName VARCHAR(100)
);

-- Course table 
CREATE TABLE Course (
  CourseID INT PRIMARY KEY,
  CourseName VARCHAR(100),
  StartTime TIME,
  EndTime TIME,
  RoomNumber VARCHAR(20),
  ProfessorID INT,
  DepartmentID INT,
  FOREIGN KEY (ProfessorID) REFERENCES Professor(ProfessorID),
  FOREIGN KEY (DepartmentID) REFERENCES Department(DepartmentID)
);

-- Enrolment table
CREATE TABLE Enrolment (
  EnrolmentID INT PRIMARY KEY,
  StudentID INT,
  CourseID INT,
  Grade VARCHAR(2),
  FOREIGN KEY (StudentID) REFERENCES Student(StudentID),
  FOREIGN KEY (CourseID) REFERENCES Course(CourseID)
);

-- Schedule table 
CREATE TABLE Schedule (
  StudentID INT,
  CourseID INT,
  PRIMARY KEY (StudentID, CourseID),
  FOREIGN KEY (StudentID) REFERENCES Student(StudentID),
  FOREIGN KEY (CourseID) REFERENCES Course(CourseID)
);
SHOW TABLES;
DESCRIBE Student;
SELECT * FROM Student WHERE StudentID = 6176544;