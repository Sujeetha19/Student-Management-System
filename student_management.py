
students = []

def add_student():
    name = input("Enter student name: ")
    mark = int(input("Enter student mark: "))

    student = {
        "name": name,
        "mark": mark
    }

    students.append(student)
    print("Student added successfully!")


def view_students():
    if len(students) == 0:
        print("No students found!")
    else:
        print("\n--- Student Details ---")
        for student in students:
            print("Name:", student["name"])
            print("Mark:", student["mark"])


def search_student():
    name = input("Enter student name: ")

    for student in students:
        if student["name"].lower() == name.lower():
            print("Student Found!")
            print("Name:", student["name"])
            print("Mark:", student["mark"])
            return

    print("Student not found!")


def delete_student():
    name = input("Enter student name to delete: ")

    for student in students:
        if student["name"].lower() == name.lower():
            students.remove(student)
            print("Student deleted successfully!")
            return

    print("Student not found!")


while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        print("Thank you for using Student Management System!")
        break

    else:
        print("Invalid choice! Try again.")

