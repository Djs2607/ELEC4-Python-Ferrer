
# Name: Dan Justin C. Ferrer
# Section: IV-BSIT-B
# Activity: P7 - Student Management System with Classes
# Date: December 5, 2026


class Student:
    def __init__(self, student_id, name, course, grade):
        self.student_id = student_id
        self.name = name
        self.course = course
        self.__grade = grade


    def display_info(self):
        print("Student ID:", self.student_id)
        print("Name:", self.name)
        print("Course/Section:", self.course)
        print("Grade:", self.__grade)


    def update_info(self, student_id, name, course):
        self.student_id = student_id
        self.name = name
        self.course = course

    
    def get_grade(self):
        return self.__grade

    
    def set_grade(self, grade):
        if isinstance(grade, (int, float)) and 0 <= grade <= 100:
            self.__grade = grade
            return True
        else:
            return False



class Subject:
    def __init__(self, subject_name):
        self.subject_name = subject_name

    def display_subject(self):
        print("Subject:", self.subject_name)



class Section:
    def __init__(self, section_name):
        self.section_name = section_name
        self.students = []

    
    def add_student(self, student):
        self.students.append(student)

    
    def display_students(self):
        print("\nSection:", self.section_name)

        for student in self.students:
            print("\n--------------------")
            student.display_info()





subject = Subject("Python Programming")


section = Section("IV-BSIT-B")


student1 = Student("2026-001", "Juan Cruz", "BSIT", 90)
student2 = Student("2026-002", "Maria Santos", "BSIT", 85)
student3 = Student("2026-003", "Pedro Reyes", "BSIT", 88)


section.add_student(student1)
section.add_student(student2)
section.add_student(student3)


print("===== STUDENT MANAGEMENT SYSTEM - Dan Justin C. Ferrer=====")
subject.display_subject()


print("\n===== UPDATE STUDENT - Dan Justin C. Ferrer =====")
student2.update_info("2026-002", "Maria Santos", "BSIT")

if student2.set_grade(92):
    print("Student information updated successfully!")
else:
    print("Invalid grade!")


print("\n===== ALL STUDENTS - Dan Justin C. Ferrer=====")
section.display_students()
