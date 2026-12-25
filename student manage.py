students = []

def add_student():
    name = input("Enter student name: ")
    marks = int(input("Enter marks: "))

    if marks >= 90:
        grade = "A+"
    elif marks >= 80:
        grade = "A"
    elif marks >= 70:
        grade = "B"
    elif marks >= 60:
        grade = "C"
    elif marks >= 33:
        grade = "D"
    else:
        grade = "F"

    student = {
        "name": name,
        "marks": marks,
        "grade": grade
    }

    students.append(student)
    print("Student added successfully!")


def show_students():
    if len(students) == 0:
        print("No students found.")
    else:
        print("\n--- Student List ---")

        for student in students:
            print("Name:", student["name"])
            print("Marks:", student["marks"])
            print("Grade:", student["grade"])

            if student["marks"] >= 33:
                print("Status: Pass")
            else:
                print("Status: Fail")

            print("-------------------")


while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. Show Students")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        show_students()

    elif choice == "3":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")