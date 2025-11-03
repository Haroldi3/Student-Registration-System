USE studentPortal;

INSERT INTO Student (StudentID, FirstName, LastName, Address, PhoneNumber, Email, DateOfBirth)
VALUES (1234567, 'Harold', 'Inirio', '11200 SW 8th Street', '7865635112', 'hinir001@fiu.edu', '2001-07-03');

SELECT * FROM Student
WHERE StudentID = 1234567 AND Email = 'hinir001@fiu.edu';

UPDATE Student
SET PhoneNumber = '3059999999'
WHERE StudentID = 1234567;

DELETE FROM Student
WHERE StudentID = 1234567;

SELECT * FROM Student
WHERE FirstName = 'Harold' AND LastName = 'Inirio';

SELECT FirstName, LastName, DateOfBirth
FROM Student
WHERE DateOfBirth < '2002-02-02';

SELECT * FROM Student
WHERE LastName = 'Inirio';

SELECT * FROM Student
WHERE FirstName LIKE 'H%';

SELECT FirstName, LastName, Email
FROM Student
ORDER BY LastName ASC;

SELECT * FROM Student
WHERE PhoneNumber LIKE '%12';
