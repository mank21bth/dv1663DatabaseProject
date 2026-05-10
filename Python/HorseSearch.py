from database import cursor

def HorseSearch():
    horse_name = input("Enter horse name: ")

    query = """
    SELECT Race.Grade, Race.Race_Name, Race.Race_Date, 
    RaceResult.Position, RaceResult.Race_Time, 
    RaceResult.Time_Difference, RaceResult.Race_Result, RaceResult.Earnings

    FROM RaceResult
    
    JOIN Race ON RaceResult.Race_ID = Race.Race_ID
    JOIN Horse ON RaceResult.Horse_ID = Horse.Horse_ID

    WHERE Horse.Horse_Name = %s
    ORDER BY Race.Race_Date;
    """

    cursor.execute(query, (horse_name,))

    results = cursor.fetchall()

    for row in results:

        grade, race_name, race_date, position, race_time, time_diff, race_result, earnings = row

        print("-" * 40)
        print("Race: " + race_name)
        print("Date: " + str(race_date))
        print("Grade: " + str(grade))
        print("Position: " + str(position))
        print("Race Time: " + str(race_time) + " seconds")
        print("Time Difference: " + str(time_diff))
        print("Result: " + race_result)
        print("Earnings: " + str(earnings) + " Yen")

def HorseWinSearch():
    horse_name = input("Enter horse name: ")

    query = """
    SELECT Race.Grade, Race.Race_Name, Race.Race_Date, RaceResult.Race_Time, RaceResult.Earnings
    FROM RaceResult

    JOIN Race ON RaceResult.Race_ID = Race.Race_ID
    JOIN Horse ON RaceResult.Horse_ID = Horse.Horse_ID

    WHERE Horse.Horse_Name = %s 
    AND RaceResult.Position = 1
    ORDER BY Race.Grade, Race.Race_Date;
    """

    cursor.execute(query, (horse_name,))

    results = cursor.fetchall()

    for row in results:
        grade, race_name, race_date, race_time, earnings = row

        print("-" * 40)
        print("Race: " + race_name)
        print("Date: " + str(race_date))
        print("Grade: " + str(grade))
        print("Race Time: " + str(race_time) + " seconds")
        print("Earnings: " + str(earnings) + " Yen")