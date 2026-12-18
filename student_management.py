
students = []

# Add Student
def add_student():
    student_id = int(input("Enter Student ID: "))

    for student in students:
        if student["id"] == student_id:
            print("Student ID already exists!")
            return

    name = input("Enter Student Name: ")
    marks = float(input("Enter Student Marks: "))

    if marks < 0 or marks > 100:
        print("Marks must be between 0 and 100!")
        return

    student = {
        "id": student_id,
        "name": name,
        "marks": marks
    }

    students.append(student)
    print("Student added successfully!")


# Display Students
def display_students():
    if not students:
        print("No student records found!")
    else:
        print("\n--- Student Records ---")
        for student in students:
            print("ID:", student["id"])
            print("Name:", student["name"])
            print("Marks:", student["marks"])
            print("--------------------")


# Search Student
def search_student():
    student_id = int(input("Enter Student ID: "))

    for student in students:
        if student["id"] == student_id:
            print("Student Found:", student)
            return

    print("Student not found!")


# Update Student
def update_student():
    student_id = int(input("Enter Student ID: "))

    for student in students:
        if student["id"] == student_id:
            name = input("Enter New Name: ")
            marks = float(input("Enter New Marks: "))

            if marks < 0 or marks > 100:
                print("Invalid marks!")
                return

            student["name"] = name
            student["marks"] = marks

            print("Student updated successfully!")
            return

    print("Student not found!")


# Delete Student
def delete_student():
    student_id = int(input("Enter Student ID: "))

    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            print("Student deleted successfully!")
            return

    print("Student not found!")


# Sort Students
def sort_students():
    students.sort(
        key=lambda s: s["marks"],
        reverse=True
    )

    print("Students sorted successfully!")
    display_students()


# Main Menu
while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Sort Students")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        display_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        sort_students()

    elif choice == "7":
        print("Thank you for using Student Management System!")
        break

    else:
        print("Invalid choice! Try again.")
