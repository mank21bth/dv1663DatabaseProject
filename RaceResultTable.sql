CREATE TABLE RaceResult(
    Race_ID INT NOT NULL,
    Horse_ID INT NOT NULL,
    Jockey_ID INT,
    Position INT,
    Race_Time DECIMAL(6, 2), 
    Time_Difference DECIMAL(4, 2),
    Race_Result CHAR(8),
    Earnings INT,

    PRIMARY KEY (Race_ID, Horse_ID),    -- Primary compostie key
    UNIQUE (Race_ID, Jockey_ID),        -- Ensures only one jockey per race

    FOREIGN KEY (Race_ID) REFERENCES Race(Race_ID),
    FOREIGN KEY (Horse_ID) REFERENCES Horse(Horse_ID),
    FOREIGN KEY (Jockey_ID) REFERENCES Jockey(Jockey_ID)
);