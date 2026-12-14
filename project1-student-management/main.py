import json
import os


class Student:
    def __init__(self, student_id, name, course, score):
        self.student_id = student_id
        self.name = name
        self.course = course
        self.score = score


class StudentManagement:
    def __init__(self):
        self.filename = "students.json"
        self.students = []
        self.load_records()

    def load_records(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as file:
                records = json.load(file)
            self.students = [
                Student(**record) for record in records
            ]

    def save_records(self):
        with open(self.filename, "w") as file:
            json.dump(
                [student.__dict__ for student in self.students],
                file,
                indent=4
            )

    def add_student(self):
        student_id = input("Enter student ID: ")

        if any(s.student_id == student_id for s in self.students):
            print("Student ID already exists.")
            return

        name = input("Enter student name: ")
        course = input("Enter course: ")
        score = float(input("Enter score: "))

        if not 0 <= score <= 100:
            print("Invalid score.")
            return

        student = Student(student_id, name, course, score)
        self.students.append(student)
        self.save_records()

        print("Student successfully registered.")

    def view_students(self):
        if not self.students:
            print("No student records available.")
            return

        for student in self.students:
            print(
                student.student_id,
                student.name,
                student.course,
                student.score
            )

    def search_student(self):
        student_id = input("Enter student ID: ")

        for student in self.students:
            if student.student_id == student_id:
                print("Name:", student.name)
                print("Course:", student.course)
                print("Score:", student.score)
                return

        print("Student not found.")


def main():
    system = StudentManagement()
    while True:
        print("\nSTUDENT MANAGEMENT SYSTEM")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            system.add_student()
        elif choice == "2":
            system.view_students()
        elif choice == "3":
            system.search_student()
        elif choice == "4":
            print("Application closed.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()