import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="613_!NumberedTick!_613",
    database="umamusume"
)

cursor = db.cursor()

print("Connected!")