from database import cursor

def TotalEarnings():
    query = """
    SELECT H.Horse_Name, SUM(RR.Earnings) AS Total_Earnings
    FROM RaceResult RR
    JOIN Horse H ON RR.Horse_ID = H.Horse_ID
    GROUP BY H.Horse_ID
    ORDER BY Total_Earnings DESC;
    """

    cursor.execute(query)

    results = cursor.fetchall()

    for row in results:
        horse_name, total_earnings = row
        print(horse_name + "\t Earnings: " + str(total_earnings) + " Yen")

def TotalWins():
    query = """
    SELECT Horse.Horse_Name, Race.Grade, COUNT(*) as Races
    FROM raceresult 
    JOIN Horse ON RaceResult.Horse_ID = Horse.Horse_ID
    JOIN Race ON RaceResult.Race_ID = Race.Race_ID
    GROUP BY Horse.Horse_ID, Race.Grade
    Order By Horse.Horse_Name, Race.Grade;
    """
    cursor.execute(query)

    results=cursor.fetchall()

    current_name = ""
    for row in results:
            
        horse_name, grade, races = row
        
        if horse_name != current_name:
            current_name = horse_name
            print("\n" + horse_name)

        print(str(grade) + "\t" + str(races))

def HorseAge():
    cursor.callproc("GetHorseAges")
    for result in cursor.stored_results():  
        rows = result.fetchall()
        print("\nHorse Ages\n")

        for row in rows:
            horse_name, status, age, birth_date, death_date = row
            print(horse_name +",\t"+ status + ",\tAge: " + str(age) + ",\tBirthday: " + str(birth_date) + ",\tDeathday: " + str(death_date))