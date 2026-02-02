import sqlite3

conn=sqlite3.connect("users.db")
cur=conn.cursor()

cur.execute("""
  create table if not exists logins(
            id integer primary key autoincrement,
            username text,
            password text
   )
 """)

cur.execute("""
CREATE TABLE IF NOT EXISTS user_sectors(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    sector TEXT
)
""")


users = [
("Hetavi Shah","HS@18jun07"),
("Aryan Hiremath","AH@14jun05"),
("Nutan Mahajan","NM@01jun07"),
("Isba Patel","IP@12may05"),
("Kunal Mahajan","KM@17jun07"),
("Gunjan Deore","GD@31oct06"),
("Devyani Mahajan","DM@29may08"),
("Mudit Verma","MV@10feb03"),
("Mansi Patil","MP@19jun07"),
("Suryansh Choudhary","SC@26feb95"),
("Abhishek Gupta","AG@10may00"),
("Lalit Mahajan","LM@29nov01"),
("Vedanti Ingle","VI@20sep00"),
("Avinash Gupta","AG@12dec99")
]

cur.executemany(
    "insert into logins(username,password) values (?,?)", users
)

conn.commit()
conn.close()
print("SQLite DB created successfully")