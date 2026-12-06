# Name: Dan Justin C. Ferrer
# Section: IV-BSIT-B
# Activity: P5 - Student Information File System
# Date: December 5, 2026


students = []

def load_students():
    try:
        with open("students.txt", "r") as file:
            for line in file:
                student_id, full_name, course_section, average = line.strip().split("|")

                student = {
                    "id": student_id,
                    "name": full_name,
                    "course": course_section,
                    "average": float(average)
                }

                students.append(student)

    except FileNotFoundError:
        pass



def save_students():
    with open("students.txt", "w") as file:
        for student in students:
            file.write(
                f"{student['id']}|{student['name']}|"
                f"{student['course']}|{student['average']}\n"
            )



def add_student():
    print("\n--- Add Student ---")

    student_id = input("Enter Student ID: ")
    full_name = input("Enter Full Name: ")
    course_section = input("Enter Course/Section: ")

    try:
        average = float(input("Enter General Average: "))

        student = {
            "id": student_id,
            "name": full_name,
            "course": course_section,
            "average": average
        }

        students.append(student)
        save_students()

        print("\nStudent record added successfully!")

    except ValueError:
        print("\nInvalid input! General average must be a number.")



def display_students():
    print("\n--- All Student Records ---")

    if not students:
        print("No student records found.")
        return

    for student in students:
        print("\nStudent ID:", student["id"])
        print("Full Name:", student["name"])
        print("Course/Section:", student["course"])
        print("General Average:", student["average"])



def search_student():
    print("\n--- Search Student ---")

    student_id = input("Enter Student ID to search: ")

    for student in students:
        if student["id"] == student_id:
            print("\nStudent Found!")
            print("Student ID:", student["id"])
            print("Full Name:", student["name"])
            print("Course/Section:", student["course"])
            print("General Average:", student["average"])
            return

    print("\nStudent record not found.")


def update_student():
    print("\n--- Update Student ---")

    student_id = input("Enter Student ID to update: ")

    for student in students:
        if student["id"] == student_id:

            print("\nEnter the new student information.")

            new_id = input("Enter New Student ID: ")
            new_name = input("Enter New Full Name: ")
            new_course = input("Enter New Course/Section: ")

            try:
                new_average = float(input("Enter New General Average: "))

                student["id"] = new_id
                student["name"] = new_name
                student["course"] = new_course
                student["average"] = new_average

                save_students()

                print("\nStudent record updated successfully!")

            except ValueError:
                print("\nInvalid input! General average must be a number.")

            return

    print("\nStudent record not found.")



load_students()

while True:
    print("\n===== STUDENT INFORMATION FILE SYSTEM =====")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student by ID")
    print("4. Update Student Information")
    print("5. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        display_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        print("\nProgram closed.")
        break

    else:
        print("\nInvalid choice! Please try again.")
