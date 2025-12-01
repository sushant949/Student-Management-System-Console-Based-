students = []

def add_student():
    name = input("Enter Name: ")
    roll = input("Enter Roll No: ")
    marks = input("Enter Marks: ")

    student = {
        "name": name,
        "roll": roll,
        "marks": marks
    }

    students.append(student)
    print("Student Added Successfully!")

def view_students():
    if not students:
        print("No Student Found")
    else:
        for s in students:
            print(s)

def search_student():
    roll = input("Enter Roll No to Search: ")
    for s in students:
        if s["roll"] == roll:
            print("Student Found:", s)
            return
    print("Student Not Found")

def delete_student():
    roll = input("Enter Roll No to Delete: ")
    for s in students:
        if s["roll"] == roll:
            students.remove(s)
            print("Student Deleted")
            return
    print("Student Not Found")


while True:
    print("\n---- STUDENT MANAGEMENT SYSTEM ----")
    print("1. Add Student")
    print("2. View Student")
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
        print("Program Closed")
        break
    else:
        print("Invalid Choice")
