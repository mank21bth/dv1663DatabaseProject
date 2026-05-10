DROP FUNCTION IF EXISTS AverageWinrate;

DELIMITER $$
CREATE FUNCTION AverageWinrate(horseId INT)
RETURNS DECIMAL(5,2)
DETERMINISTIC
BEGIN
    DECLARE total_races INT;
    DECLARE wins INT;
    DECLARE winrate DECIMAL(5,2);
	
    /*total number of races*/
    SELECT COUNT(*)  
    INTO total_races
    FROM RaceResult
    WHERE Horse_ID = horseId
    AND Position IS NOT NULL;

    SELECT COUNT(*)
    INTO wins
    FROM RaceResult
    WHERE Horse_ID = horseId
    AND Position = 1;

	/*avoids division of zero*/
    IF total_races = 0 THEN
        RETURN 0;
    END IF;
    SET winrate = (wins / total_races);
    RETURN winrate;
END $$

Select Horse.Horse_Name, AverageWinrate(Horse_ID) AS Winrate
from Horse
Order by WinRate desc;