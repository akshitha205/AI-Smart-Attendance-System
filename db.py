import mysql.connector
from config import HOST, USER, PASSWORD, DATABASE

connection = mysql.connector.connect(
    host=HOST,
    user=USER,
    password=PASSWORD,
    database=DATABASE
)

cursor = connection.cursor(dictionary=True)