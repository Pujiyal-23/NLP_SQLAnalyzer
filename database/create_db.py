import sqlite3

conn = sqlite3.connect("company.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS employees(
id INTEGER PRIMARY KEY,
name TEXT,
age INTEGER,
department TEXT,
salary INTEGER
)
""")

cursor.execute("""
INSERT INTO employees(name,age,department,salary)
VALUES
('John',25,'IT',50000),
('Sara',28,'HR',45000),
('Mike',30,'Finance',60000)
""")

conn.commit()
conn.close()

print("Database Created")