from db import cursor

cursor.execute("SHOW TABLES")

tables = cursor.fetchall()

print(tables)