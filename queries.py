import os
import mysql.connector
from dotenv import load_dotenv


load_dotenv()

connection = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT", 3306)),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)
cursor = connection.cursor()

# Query 1: select colume using where clause

query1 = """
SELECT *
FROM ipl_matches
WHERE city='kolkata';
"""

cursor.execute(query1)

print("Query 1 Result")
for row in cursor.fetchall():
    print(row)



# Query 2: GROUP BY with COUNT

query2 = """
SELECT winner, COUNT(*) AS total_wins
FROM ipl_matches
GROUP BY winner;
"""

cursor.execute(query2)

print("\nQuery 2 Result")

for row in cursor.fetchall():
    print(row)



# Query 3: HAVING clause

query3 = """
SELECT winner, COUNT(*) AS total_wins
FROM ipl_matches
GROUP BY winner
HAVING COUNT(*) > 50;
"""

cursor.execute(query3)

print("\nQuery 3 Result")

for row in cursor.fetchall():
    print(row)



# Query 4: ORDER BY + LIMIT

query4 = """
SELECT winner, COUNT(*) AS wins
FROM ipl_matches
GROUP BY winner
ORDER BY wins DESC
LIMIT 10;
"""

cursor.execute(query4)

print("\nTop 10 Teams")

for row in cursor.fetchall():
    print(row)



# Query 5: AND condition

query5 = """
SELECT city, winner, result_margin
FROM ipl_matches
WHERE city='Mumbai'
AND result_margin > 50;
"""

cursor.execute(query5)

print("\nQuery 5 Result")

for row in cursor.fetchall():
    print(row)



# Query 6: BETWEEN operator

query6 = """
SELECT id, date, winner
FROM ipl_matches
WHERE YEAR(date) BETWEEN 2018 AND 2020;
"""

cursor.execute(query6)

print("\nQuery 6 Result")

for row in cursor.fetchall():
    print(row)
