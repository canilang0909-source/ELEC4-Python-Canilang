# Full Name: Harold Canilang
# Section: IV-BSIT-A
# Activity Code: p7_classes
# Date: November 22, 2026

# Class para sa subject
class Subject:
    def __init__(self, name, code):
        self.name = name
        self.code = code


# Class para sa student
class Student:
    def __init__(self, student_id, name, course, grade):
        self.student_id = student_id
        self.name = name
        self.course = course
        self.__grade = grade  # Private attribute

    # Display student information
    def display_student(self):
        print("\nStudent ID:", self.student_id)
        print("Full Name:", self.name)
        print("Course:", self.course)
        print("Grade:", self.__grade)

    # Get private grade
    def get_grade(self):
        return self.__grade

    # Update grade with validation
    def update_grade(self, new_grade):
        if 0 <= new_grade <= 100:
            self.__grade = new_grade
            print("Grade updated successfully!")
        else:
            print("Invalid grade! Please enter 0-100.")

        # Update student name
    def update_name(self, new_name):
        self.name = new_name
        print("Student name updated successfully!")

        # Update student ID
    def update_student_id(self, new_id):
        self.student_id = new_id
        print("Student ID updated successfully!")

    # Update student course
    def update_course(self, new_course):
        self.course = new_course
        print("Student course updated successfully!")


# Class para sa section
class Section:
    def __init__(self, name, subject):
        self.name = name
        self.subject = subject
        self.students = []

    # Add student sa section
    def add_student(self, student):
        self.students.append(student)

    # Display section and all students
    def display_section(self):
        print("\n===== SECTION INFORMATION =====")
        print("Section:", self.name)
        print("Subject:", self.subject.name)
        print("Subject Code:", self.subject.code)

        print("\n===== STUDENT LIST =====")

        for student in self.students:
            student.display_student()


# Create subject and section
subject = Subject("Elec4", "PY101")
section = Section("IV-BSIT-A", subject)

# Create three student objects
student1 = Student("Ling-01", "Harold Canilang", "BSIT", 80)
student2 = Student("Ling-02", "Charlene Pantaleon", "BSIT", 85)
student3 = Student("Ling-03", "Yearner Ako", "BSIT", 88)
student4 = Student("Ling-04", "Year Ako", "BSIT", 88)


# Add students to the section
section.add_student(student1)
section.add_student(student2)
section.add_student(student3)
section.add_student(student4)


# Update Charlene's grade
print("===== UPDATING STUDENT =====")
student1.update_grade(96)
student1.update_name("HEHEHE")
student1.update_course("BSIT-A")
student1.update_student_id("Ling-07")





# Display all students
section.display_section()
