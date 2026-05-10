from database import cursor

def HorseRivalry():
    horse = input("Enter Horse Name: ")
    cursor.callproc('GetRivalRaces', [horse])
    for result in cursor.stored_results():

        rows = result.fetchall()

        current_race = ""

        for row in rows:
            race_date, race, horse_name, pos = row

            if race != current_race:
                current_race = race
                print("\n"+ str(race_date) + " " + race)

            print(f"{horse_name} - Position {pos}")

def JockeyHorses():
    query = """
    SELECT DISTINCT Jockey.Jockey_Name, Horse.Horse_Name
    FROM RaceResult
    JOIN Jockey ON RaceResult.Jockey_ID = Jockey.Jockey_ID
    JOIN Horse ON RaceResult.Horse_ID = Horse.Horse_ID
    ORDER BY Jockey.Jockey_Name, Horse.Horse_Name;
    """

    cursor.execute(query)
    results = cursor.fetchall()
    
    current_jockey = ""

    for row in results:
        jockey_name, horse_name = row
        if jockey_name != current_jockey:
            current_jockey = jockey_name
            print("\n" + jockey_name + ":")

        print(horse_name)

def HorseWinrate():
    query = """
    Select Horse.Horse_Name, AverageWinrate(Horse_ID) AS Winrate
    from Horse
    Order by WinRate desc;
    """
    cursor.execute(query)
    results = cursor.fetchall()
    print("Horse Name:\tWinrate")
    for row in results:
        horse_name, winrate = row
        print(horse_name + ":\t" + str(winrate))