# Full Name: Harold Canilang
# Section: IV-BSIT-A
# Activity Code: p5_file_system
# Date: November 21, 2026

# Empty list kung saan ilalagay ung student records
student_records = []

# Load existing records from students.txt
try:
    with open("students.txt", "r") as file:
        for line in file:
            student_data = line.strip().split("|")
            student_records.append(student_data)

except FileNotFoundError:
    pass  # Continue lang kahit wala pang students.txt


# Function para i-save ung records sa text file
def save_student_records():
    with open("students.txt", "w") as file:
        for student in student_records:
            file.write(student[0] + "|" + student[1] + "|" + student[2] + "|" + student[3] + "\n")


# Function para mag-add ng bagong student
def add_student():
    try:
        student_id = input("Enter Student ID: ")
        full_name = input("Enter Full Name: ")
        course_section = input("Enter Course/Section: ")
        general_average = float(input("Enter General Average: "))

        # Ilalagay ung information sa isang list
        new_student = [student_id, full_name, course_section, str(general_average)]

        student_records.append(new_student)

        # Save agad para hindi mawala ung bagong record
        save_student_records()

        print("Student added successfully!")

    except ValueError:
        print("Invalid input! Please enter a valid number for average.")


# Function para ipakita lahat ng student records
def display_all_students():
    if len(student_records) == 0:
        print("No student records found.")

    else:
        for student in student_records:
            print("\nStudent ID:", student[0])
            print("Full Name:", student[1])
            print("Course/Section:", student[2])
            print("General Average:", student[3])


# Function para maghanap ng student gamit ang ID
def search_student_by_id():
    search_id = input("Enter Student ID to search: ")

    for student in student_records:
        if student[0] == search_id:
            print("\nStudent Found!")
            print("Student ID:", student[0])
            print("Full Name:", student[1])
            print("Course/Section:", student[2])
            print("General Average:", student[3])
            return

    print("Student not found.")


# Function para mag-update ng existing student information
def update_student_information():
    search_id = input("Enter Student ID to update: ")

    for student in student_records:
        if student[0] == search_id:
            try:
                student[1] = input("Enter New Full Name: ")
                student[2] = input("Enter New Course/Section: ")
                student[3] = str(float(input("Enter New General Average: ")))

                # Save ang updated information sa file
                save_student_records()

                print("Student updated successfully!")
                return

            except ValueError:
                print("Invalid input! Please enter a valid number for average.")
                return

    print("Student not found.")


# Main menu kung saan pipili ung user ng gagawin
while True:
    print("\n===== STUDENT RECORD SYSTEM =====")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student by ID")
    print("4. Update Student Information")
    print("5. Exit")

    try:
        menu_choice = int(input("Enter your choice: "))

        if menu_choice == 1:
            add_student()

        elif menu_choice == 2:
            display_all_students()

        elif menu_choice == 3:
            search_student_by_id()

        elif menu_choice == 4:
            update_student_information()

        elif menu_choice == 5:
            print("Exiting program...")
            break

        else:
            print("Invalid choice! Please select from 1 to 5.")

    except ValueError:
        print("Invalid input! Please enter a number.")
