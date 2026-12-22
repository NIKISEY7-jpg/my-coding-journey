import sqlite3

con = sqlite3.connect("college.db")
cur = con.cursor()

cur.execute("select * FROM students where marks >87")
print("good marks:", cur.fetchall())

con.close()