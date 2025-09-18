import mysql.connector

# connect to MySQL
def get_connection():
    return mysql.connector.connect(
    host="localhost",
    user="root",          # your MySQL username
    password="reshma@5254",  # put your password here
    database="student_db"  # an existing database
)
print("✅ Successfully connected to MySQL!")


