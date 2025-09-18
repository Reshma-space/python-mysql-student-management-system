from student_management import StudentDB
# ====================== MANAGEMENT SYSTEM ======================
class StudentManagementSystem:
    def __init__(self):
        self.db = StudentDB(password="reshma@5254")  # change password
    def calculate_grade(self, marks): 
        if marks>=140:
            return "A"  
        elif marks>=100:
            return "B"
        elif marks>=85:
            return "C"
        elif marks>=40:
            return "D"
        else:
            return "F" 

    def menu(self):
        while True:
            print("\n===== Student Management System =====")
            print("1. Add Student")
            print("2. View All Students")
            print("3. Student Update")
            print("4. Delete Student")
            print("5. Search Student by ID")
            print("6. Exit")

            choice = input("Enter choice: ")

            if choice == "1":
                name = input("Enter name: ")
                course = input("Enter course: ")
                marks = int(input("Enter marks: "))
                grade = self.calculate_grade(marks)
                percentage = float(input("Enter percentage:"))
                phonenumber = input("Enter phonenumber:")
                self.db.add_student(name, course, marks, grade, percentage, phonenumber)

            elif choice == "2":
                self.db.view_students()

            elif choice == "3":
                sid = int(input("Enter Student ID: "))
                marks = int(input("Enter new marks: "))
                grade = self.calculate_grade(marks)
                percentage = float(input("Enter new percentage:"))
                phonenumber = int(input("Enter new phonenumber:"))
                self.db.update_student(sid, marks, grade, percentage, phonenumber)

            elif choice == "4":
                sid = int(input("Enter Student ID: "))
                self.db.delete_student(sid)

            elif choice == "5":
                sid = int(input("Enter Student ID: "))
                self.db.search_student(sid)

            elif choice == "6":
                print("👋 Exiting...")
                break

            else:
                print("⚠️ Invalid choice, try again!")
    # ====================== MAIN ======================
if __name__ == "__main__":
    sms = StudentManagementSystem()
    sms.menu()            
