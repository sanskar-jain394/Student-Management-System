from operations import *
from analytics import *
from reports import *

while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Search Student")
    print("6. Analytics")
    print("7. Export Reports")
    print("8. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        update_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        search_student()

    elif choice == "6":
        show_analytics()

    elif choice == "7":
        export_reports()

    elif choice == "8":
        print("Program Closed")
        break

    else:
        print("Invalid Choice")