import csv
import sqlite3

# database connection
conn = sqlite3.connect("users.db")
cursor = conn.cursor()

# users table creation
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT
)
""")

# read users from the csv file
with open("users.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        name = row["name"]
        email = row["email"]

        cursor.execute(
            "INSERT INTO users (name, email) VALUES (?, ?)",
            (name, email)
        )

conn.commit()

# print all users from the database
cursor.execute("SELECT * FROM users")
users = cursor.fetchall()

print("ID".ljust(5) + "Name".ljust(10) + "Email")
for user in users:
    print(str(user[0]).ljust(5) + user[1].ljust(10) + user[2])

conn.close()
