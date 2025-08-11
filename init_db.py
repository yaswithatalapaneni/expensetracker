import sqlite3

# Connect to SQLite database (creates file if it doesn't exist)
conn = sqlite3.connect("expense.db")

# Create a cursor object
cursor = conn.cursor()

# Create the expenses table with category
cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    amount REAL NOT NULL,
    details TEXT NOT NULL,
    category TEXT NOT NULL,
    date TEXT NOT NULL
)
""")

# Commit changes and close connection
conn.commit()
conn.close()

print("Database initialized successfully with category column!")
