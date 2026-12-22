import json
from datetime import datetime

FILE_NAME = "students.json"


# ==============================
# Student Class
# ==============================

class Student:

    def __init__(self, name, age, course, city):
        self.name = name
        self.age = age
        self.course = course
        self.city = city
        self.date_added = str(datetime.now())

    def display(self):
        print("\nName:", self.name)
        print("Age:", self.age)
        print("Course:", self.course)
        print("City:", self.city)
        print("Date Added:", self.date_added)

    def to_dict(self):
        return {
            "name": self.name,
            "age": self.age,
            "course": self.course,
            "city": self.city,
            "date_added": self.date_added
        }


# ==============================
# Load Students
# ==============================

def load_students():

    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        print("Error: Student data file is corrupted.")
        return []


# ==============================
# Save Students
# ==============================

def save_students(students):

    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


# ==============================
# Add Student
# ==============================

def add_student(students):

    try:

        print("\n===== ADD STUDENT =====")

        name = input("Enter student name: ")
        age = int(input("Enter student age: "))
        course = input("Enter course: ")
        city = input("Enter city: ")

        student = Student(name, age, course, city)

        students.append(student.to_dict())

        save_students(students)

        print("\nStudent added successfully!")

    except ValueError:
        print("\nError: Age must be a number.")


# ==============================
# View Students
# ==============================

def view_students(students):

    if len(students) == 0:
        print("\nNo students found.")
        return

    print("\n========== STUDENT LIST ==========")

    for index, student in enumerate(students, start=1):

        print("\nStudent", index)
        print("--------------------")
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Course:", student["course"])
        print("City:", student["city"])
        print("Date Added:", student["date_added"])


# ==============================
# Search Student
# ==============================

def search_student(students):

    name = input("\nEnter student name to search: ")

    found = False

    for student in students:

        if student["name"].lower() == name.lower():

            print("\n===== STUDENT FOUND =====")

            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Course:", student["course"])
            print("City:", student["city"])

            found = True
            break

    if not found:
        print("\nStudent not found.")


# ==============================
# Update Student
# ==============================

def update_student(students):

    name = input("\nEnter student name to update: ")

    for student in students:

        if student["name"].lower() == name.lower():

            try:

                print("\nEnter new details")

                student["age"] = int(input("Enter new age: "))
                student["course"] = input("Enter new course: ")
                student["city"] = input("Enter new city: ")

                save_students(students)

                print("\nStudent details updated successfully!")

                return

            except ValueError:

                print("\nError: Age must be a number.")
                return

    print("\nStudent not found.")


# ==============================
# Delete Student
# ==============================

def delete_student(students):

    name = input("\nEnter student name to delete: ")

    for student in students:

        if student["name"].lower() == name.lower():

            students.remove(student)

            save_students(students)

            print("\nStudent deleted successfully!")

            return

    print("\nStudent not found.")


# ==============================
# Main Program
# ==============================

def main():

    students = load_students()

    while True:

        print("\n")
        print("====================================")
        print("       STUDENT MANAGEMENT SYSTEM")
        print("====================================")

        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            add_student(students)

        elif choice == "2":

            view_students(students)

        elif choice == "3":

            search_student(students)

        elif choice == "4":

            update_student(students)

        elif choice == "5":

            delete_student(students)

        elif choice == "6":

            print("\nThank you for using Student Management System!")
            break

        else:

            print("\nInvalid choice. Please select 1-6.")


# Start program

if __name__ == "__main__":
    main()