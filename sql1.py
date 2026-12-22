import sqlite3

con = sqlite3.connect("college.db")
cur = con.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS students (name Text,marks Integer)")

cur.execute("INSERT INTO students VALUES ('Nikhil', 90)")
cur.execute("INSERT INTO students VALUES ('USMAN', 85)")

con.commit()

cur.execute("SELECT * FROM students")
print(cur.fetchall())

con.close()