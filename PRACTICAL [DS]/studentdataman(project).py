class StudentDatabase:
    def __init__(self):
        self.students = {}

    def add_student(self):
        roll_no = input("Enter Roll Number: ")

        if roll_no in self.students:
            print("Student Record Already Exists!")
            return

        name = input("Enter Student Name: ")
        branch = input("Enter Branch: ")
        cgpa = input("Enter CGPA: ")

        self.students[roll_no] = {
            "Name": name,
            "Branch": branch,
            "CGPA": cgpa
        }

        print("Student Added Successfully!")

    def search_student(self):
        roll_no = input("Enter Roll Number to Search: ")

        if roll_no in self.students:
            print("\nStudent Found")
            print("Roll No :", roll_no)

            for key, value in self.students[roll_no].items():
                print(key, ":", value)
        else:
            print("Student Not Found!")

    def update_student(self):
        roll_no = input("Enter Roll Number to Update: ")

        if roll_no in self.students:
            name = input("New Name: ")
            branch = input("New Branch: ")
            cgpa = input("New CGPA: ")

            self.students[roll_no] = {
                "Name": name,
                "Branch": branch,
                "CGPA": cgpa
            }

            print("Record Updated Successfully!")
        else:
            print("Student Not Found!")

    def delete_student(self):
        roll_no = input("Enter Roll Number to Delete: ")

        if roll_no in self.students:
            del self.students[roll_no]
            print("Record Deleted Successfully!")
        else:
            print("Student Not Found!")

    def display_students(self):
        if len(self.students) == 0:
            print("Database Empty!")
            return

        print("\n===== STUDENT DATABASE =====")

        for roll_no, details in self.students.items():
            print("\nRoll No :", roll_no)

            for key, value in details.items():
                print(key, ":", value)


db = StudentDatabase()

while True:
    print("\n===== STUDENT DATABASE MANAGEMENT =====")
    print("1. Add Student")
    print("2. Search Student")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Display All Students")
    print("6. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        db.add_student()

    elif choice == "2":
        db.search_student()

    elif choice == "3":
        db.update_student()

    elif choice == "4":
        db.delete_student()

    elif choice == "5":
        db.display_students()

    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")