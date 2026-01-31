# Student Management System
students = []

def add_student():
    name = input("Enter student name: ")
    age = input("Enter student age: ")
    student_class = input("Enter student class: ")
    roll_no = input("Enter student roll number: ")
    student = {"Name": name, "Age": age, "Class": student_class, "Roll No": roll_no}
    students.append(student)
    print("Student added successfully!")

def view_students():
    if not students:
        print("No students found.")
        return
    for i, student in enumerate(students, 1):
        print(f"{i}. Name: {student['Name']}, Age: {student['Age']}, Class: {student['Class']}, Roll No: {student['Roll No']}")

def delete_student():
    roll_no = input("Enter the Roll No of the student to delete: ")
    for student in students:
        if student["Roll No"] == roll_no:
            students.remove(student)
            print("Student removed successfully!")
            return
    print("Student not found!")

def main_menu():
    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Delete Student")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ")
        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            delete_student()
        elif choice == "4":
            break
        else:
            print("Invalid choice! Enter 1-4.")

if __name__ == "__main__":
    main_menu()
