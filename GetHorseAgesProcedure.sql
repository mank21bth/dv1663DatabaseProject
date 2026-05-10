DROP PROCEDURE IF EXISTS GetHorseAges;

DELIMITER $$
	CREATE PROCEDURE GetHorseAges()
	BEGIN
	SELECT Horse.Horse_Name, 
		CASE 
			WHEN Horse.Death_Date IS NULL THEN 'Alive' 
			ELSE 'Dead'  
		END as Status, 
		
		CASE 
			WHEN Horse.Death_Date IS NULL THEN TIMESTAMPDIFF(YEAR, Horse.Birth_Date, CURRENT_DATE()) 
			ELSE TIMESTAMPDIFF(YEAR, Horse.Birth_Date, Horse.Death_Date)
		END AS Age,
		Horse.Birth_Date,
		Horse.Death_Date
		
	FROM Horse
	Order by Status, Horse.Birth_Date Desc;
END $$

CALL GetHorseAges();