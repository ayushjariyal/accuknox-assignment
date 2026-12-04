import requests
import sqlite3

# database connection
conn = sqlite3.connect("books.db")
cursor = conn.cursor()

# books table creation
cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    author TEXT,
    year INTEGER
)
""")

# open library api
url = "https://openlibrary.org/search.json?q=python&limit=10"
response = requests.get(url)

if response.status_code == 200:
    print("Books fetched successfully.")
    data = response.json()
    books = data["docs"]

    for book in books:
        title = book.get("title", "Unknown")

        # get the first author if available, otherwise set to "Unknown"
        authors = book.get("author_name", ["Unknown"])
        author = authors[0]

        year = book.get("first_publish_year")

        cursor.execute(
            "INSERT INTO books (title, author, year) VALUES (?, ?, ?)",
            (title, author, year)
        )

    conn.commit()
    print("Books stored in database.")
else:
    print("Request failed:", response.status_code)

# print all books from the database
cursor.execute("SELECT * FROM books")
rows = cursor.fetchall()

for row in rows:
    print()
    print("ID:", row[0])
    print("Title:", row[1])
    print("Author:", row[2])
    print("Publication Year:", row[3])

conn.close()
