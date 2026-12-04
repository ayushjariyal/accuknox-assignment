# AccuKnox Assignment

## Overview

This project has three small Python tasks:

1. **Task 1** gets book data from an API and saves it in a SQLite database.
2. **Task 2** gets student scores from an API, finds the average score and draws a bar chart.
3. **Task 3** reads users from a CSV file and saves them in a SQLite database.
4. **Task 4** is a link to the most complex Python code I have written.
5. **Task 5** is a link to the most complex database code I have written.

Tasks 1 to 3 are each in their own folder and have their own `main.py` file.

```
accuknox/
├── task1/
│   └── main.py
├── task2/
│   └── main.py
├── task3/
│   ├── main.py
│   └── users.csv
├── requirements.txt
└── README.md
```

## Technologies Used

- **Python 3**
- **requests**: to call the APIs
- **sqlite3**: to save data in a database (comes with Python)
- **csv**: to read the CSV file (comes with Python)
- **matplotlib**: to draw the bar chart

## Installation Instructions

1. Install Python 3 on your computer.
2. Open a terminal in the project folder.
3. Create a virtual environment:

   ```
   python -m venv venv
   ```

4. Turn on the virtual environment:

   - Windows:
     ```
     venv\Scripts\activate
     ```
   - Mac / Linux:
     ```
     source venv/bin/activate
     ```

5. Install the needed packages:

   ```
   pip install -r requirements.txt
   ```

## Task 1: Books API and SQLite

This task gets a list of books from the free Open Library API:

```
https://openlibrary.org/search.json?q=python&limit=10
```

What the code does:

1. Connects to `books.db` and creates a `books` table if it does not exist yet.
2. Sends a GET request to the API.
3. If the request works, it takes the title, author and publication year of each book.
4. Saves each book in the database.
5. Reads all the books back from the database and prints them.

## Task 2: Student Scores Visualization

The assignment did not give a student scores API, so I made one on [MockAPI](https://mockapi.io). It returns data like this:

```json
[
  { "name": "Rahul", "score": 80 },
  { "name": "Aman", "score": 90 },
  { "name": "Priya", "score": 70 }
]
```

What the code does:

1. Sends a GET request to the student API.
2. Puts each student's name in one list and their score in another list.
3. Adds up all the scores.
4. Finds the average score and prints it.
5. Draws a bar chart with one bar for each student.
6. Saves the chart as `scores_chart.png` and shows it on the screen.

## Task 3: CSV Data Import

This task reads users from `users.csv`. The file looks like this:

```
name,email
Rahul,rahul@example.com
Aman,aman@example.com
```

What the code does:

1. Connects to `users.db` and creates a `users` table if it does not exist yet.
2. Reads the CSV file with `csv.DictReader`, so each row can be used by column name.
3. Saves each name and email in the database. It uses `?` placeholders in the query, which keeps it safe from SQL injection.
4. Reads all the users back from the database and prints them in a table.

## Task 4: Most Complex Python Code

Here is a link to the most complex Python code I have written:

[workflow.py](https://github.com/ayushjariyal/pyFlow/blob/master/backend/app/models/workflow.py)

## Task 5: Most Complex Database Code

Here is a link to the most complex database code I have written:

[engine.py](https://github.com/ayushjariyal/pyFlow/blob/fff33579c55dd9973786bc127812be64890f310f/backend/app/scheduler/engine.py#L149)

## How to Run Each Task

Turn on the virtual environment first. Then go into the task folder and run `main.py`.

**Task 1**

```
cd task1
python main.py
```

**Task 2**

```
cd task2
python main.py
```

**Task 3**

```
cd task3
python main.py
```

Each script must be run from inside its own folder, because it looks for files (like `users.csv`) in that folder and saves its output there.

## Assumptions

- You are connected to the internet when you run Task 1 and Task 2.
- The Open Library API and the MockAPI link are working.
- Every student in the API has a `name` and a `score`, and scores are out of 100.
- `users.csv` has a header row with `name` and `email` columns.
- Some books from Open Library have no author or year. If the author is missing, it is saved as "Unknown". If the year is missing, it is left empty.
- Every time a script runs, it adds the data again. So running a task twice gives duplicate rows. Delete the `.db` file to start fresh.

## Error Handling

- **Task 1** checks if the API request worked (status code 200). If it did not, it prints the error code and skips saving. It also uses `.get()` so a missing title, author or year does not crash the program.
- **Task 2** only works out the average and draws the chart if at least one score came back. This stops a divide by zero error when the list is empty.
- **Task 3** uses parameterized queries (`?`), so strange text in the CSV file cannot break the SQL query.
- In all tasks, `CREATE TABLE IF NOT EXISTS` makes sure the program does not fail if the table is already there.

## Output Screenshots

**Task 1: Books API and SQLite**

```
Books fetched successfully.
Books stored in database.

ID: 1
Title: Learning Python
Author: Mark Lutz
Publication Year: 1999

ID: 2
Title: Python For Data Analysis
Author: Wes McKinney
Publication Year: 2012
...
```

**Task 2: Student Scores Visualization**

```
Average score: 80.0 / 100
```

![Student scores chart](task2/scores_chart.png)

**Task 3: CSV Data Import**

```
ID   Name      Email
1    Rahul     rahul@example.com
2    Aman      aman@example.com
3    Priya     priya@example.com
4    Neha      neha@example.com
5    Rohan     rohan@example.com
...
```
