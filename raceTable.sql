CREATE TABLE Race (
	Race_ID int PRIMARY KEY NOT NULL,
    Race_Name VARCHAR(50) NOT NULL,
    Race_Date DATE NOT NULL,
    Race_Course CHAR(16) NOT NULL,
    Grade CHAR(8),
    Track CHAR(8) NOT NULL,
    Distance INT NOT NULL
    );