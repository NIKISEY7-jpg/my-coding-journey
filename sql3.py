import sqlite3

con = sqlite3.connect("college.db")
cur = con.cursor()

cur.execute("UPDATE students SET marks = 95 where name = 'USMAN'")
cur.execute("UPDATE students SET marks = 90 WHERE name = 'Nikhil'")
con.commit()

cur.execute("select * FROM students")
print(cur.fetchall())
con.close()