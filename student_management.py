import mysql.connector
from connect_mysql import get_connection

# ====================== DATABASE CLASS ======================
class StudentDB:
    def __init__(self, host="localhost", user="root", password="", database="student_db"):
        try:
            self.conn = mysql.connector.connect(
                host=host,
                user=user,
                password=password,
                database=database
            )
            self.cursor = self.conn.cursor()
            print("✅ Connected to MySQL Database")
        except mysql.connector.Error as err:
            print(f"Database connection error: {err}")
            exit()

    def add_student(self, name, course, marks, grade, percentage, phonenumber):
        # print(name, course, marks, grade, percentage, phonenumber) 
        sql = """INSERT INTO students 
                 (name, course, marks, grade, percentage, phonenumber) 
                 VALUES (%s, %s, %s, %s, %s, %s)"""
        self.cursor.execute(sql, (name, course, marks, grade, percentage, phonenumber))
        self.conn.commit()
        print("🎉 Student added successfully")

    def view_students(self):
        self.cursor.execute("SELECT * FROM students")
        rows = self.cursor.fetchall()
        print("\nID | Name | Course | Marks | Grade | Percentage | Phone")
        print("-" * 90)
        for row in rows:
            print(f"{row[0]} | {row[1]} | {row[2]} | {row[3]} | {row[4]} | {row[5]} | {row[6]}")

    def update_student(self, student_id, new_marks, new_grade, new_percentage, new_phonenumber):
        sql = """UPDATE students 
                 SET marks = %s, grade = %s, percentage = %s, phonenumber = %s 
                 WHERE id = %s"""
        self.cursor.execute(sql, (new_marks, new_grade, new_percentage, new_phonenumber, student_id))
        self.conn.commit()
        print("✅ Student updated")

    def delete_student(self, student_id):
        sql = "DELETE FROM students WHERE id = %s"
        self.cursor.execute(sql, (student_id,))
        self.conn.commit()
        print("🗑️ Student deleted")

    def search_student(self, student_id):
        sql = "SELECT * FROM students WHERE id = %s"
        self.cursor.execute(sql, (student_id,))
        row = self.cursor.fetchone()
        if row:
            print(f"✅ Found: {row}")
        else:
            print("⚠️ Student not found")

    def __del__(self):
        try:
            if hasattr(self, "cursor") and self.cursor:
                self.cursor.close()
            if hasattr(self, "conn") and self.conn:
                self.conn.close()
        except:
            pass
