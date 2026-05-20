
import json


# Load Data
def load_data():
    try:
        with open("students.json", "r") as file:
            return json.load(file)
    except:
        return []


# Save Data
def save_data(data):
    with open("students.json", "w") as file:
        json.dump(data, file, indent=4)
        
        
# Add Student
def add_student():

    students = load_data()

    student = {
        "id": input("Enter Student ID: "),
        "name": input("Enter Full Name: "),
        "age": int(input("Enter Age: ")),
        "course": input("Enter Course: "),
        "marks1": float(input("Enter Subject 1 Marks: ")),
        "marks2": float(input("Enter Subject 2 Marks: ")),
        "marks3": float(input("Enter Subject 3 Marks: ")),
        "email": input("Enter Email: ")
    }

    students.append(student)

    save_data(students)

    print("Student Added Successfully")
    
    # View Students
def view_students():

    students = load_data()

    if not students:
        print("No Students Found")
        return

    for s in students:

        print("\n-------------------")
        print("ID:", s["id"])
        print("Name:", s["name"])
        print("Age:", s["age"])
        print("Course:", s["course"])
        print("Marks1:", s["marks1"])
        print("Marks2:", s["marks2"])
        print("Marks3:", s["marks3"])
        print("Email:", s["email"])
        
# Update Student
def update_student():

    students = load_data()

    sid = input("Enter Student ID to Update: ")

    for s in students:

        if s["id"] == sid:

            s["name"] = input("Enter New Name: ")
            s["course"] = input("Enter New Course: ")

            save_data(students)

            print("Student Updated Successfully")

            return

    print("Student Not Found")
    
    # Delete Student
def delete_student():

    students = load_data()

    sid = input("Enter Student ID to Delete: ")

    for s in students:

        if s["id"] == sid:

            students.remove(s)

            save_data(students)

            print("Student Deleted Successfully")

            return

    print("Student Not Found")
    
    
# Search Student
def search_student():

    students = load_data()

    keyword = input("Enter Name, ID or Course: ")

    for s in students:

        if (keyword.lower() in s["name"].lower() or
            keyword == s["id"] or
            keyword.lower() in s["course"].lower()):

            print("\nStudent Found")
            print(s)    