CREATE DATABASE student_db;
USE student_db;

CREATE TABLE  students(
    id INT AUTO_INCREMENT PRIMARY KEY auto_increment,
    name VARCHAR(100),
    course VARCHAR(50),
    marks INT,
    grade varchar(2),
    percentage float,
    phonenumber varchar(10)
);
select *
from students;