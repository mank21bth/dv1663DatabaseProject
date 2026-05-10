DROP PROCEDURE IF EXISTS GetRivalRaces;

DELIMITER $$
CREATE PROCEDURE GetRivalRaces(IN HorseSearch VARCHAR(50))
BEGIN
    SELECT 
		SearchedRace.Race_Date,
		SearchedRace.Race_Name,
        OtherHorse.Horse_Name,
        OtherResults.Position
        
    FROM Horse SearchedHorse 	-- Alias for the searched horse
    
    -- Every race that the searched horse has been apart off
    JOIN RaceResult SearchedResults
        ON SearchedHorse.Horse_ID = SearchedResults.Horse_ID
        
	-- Every entry from the races that the searched horse was appart off
    JOIN RaceResult OtherResults
        ON SearchedResults.Race_ID = OtherResults.Race_ID
        
	-- The horse entry for each horse that was appart of all race entries. Used to change horse id to horse name
    JOIN Horse OtherHorse
        ON OtherResults.Horse_ID = OtherHorse.Horse_ID
	
    -- Race entires for every race the searched horse was appart of. Used to change race id to race name 
    JOIN Race SearchedRace
        ON SearchedResults.Race_ID = SearchedRace.Race_ID
	
    -- Searched Horse filter
    WHERE SearchedHorse.Horse_Name = HorseSearch
    
    -- Filter to remove raced where only the searched horse was appart of
    AND SearchedResults.Race_ID IN (
        SELECT Race_ID
        FROM RaceResult
        GROUP BY Race_ID
        HAVING COUNT(DISTINCT Horse_ID) > 1
    )
    ORDER BY SearchedRace.Race_Date, OtherResults.Position;
END $$
