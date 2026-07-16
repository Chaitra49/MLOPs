from employee import *
from student import *
from csv_export import csv_convert

def employee_menu():
    while True:
        print("\n=======================")
        print("  EMPLOYEE DB SYSTEM   ")
        print("=======================")
        print("1. Create Employee")
        print("2. Print Value (All)")
        print("3. Read/Search Employee")
        print("4. Remove Employee")
        print("5. Export to CSV")
        print("6. Back to Main Menu")

        try:
            op = int(input("\nEnter operation choice (1-6): "))
            if op == 1:
                create_employee()
            elif op == 2:
                print_employee()
            elif op == 3:
                read_employee()
            elif op == 4:
                remove_employee()
            elif op == 5:
                csv_convert("employee") # Routed explicitly
            elif op == 6:
                break
            else:
                print("Invalid choice, please select 1 to 6.")
        except ValueError:
            print("Please enter a valid number.")

def student_menu():
    while True:
        print("\n=======================")
        print("   STUDENT DB SYSTEM   ")
        print("=======================")
        print("1. Create Student")
        print("2. Print Value (All)")
        print("3. Read/Search Student")
        print("4. Remove Student")
        print("5. Export to CSV")
        print("6. Back to Main Menu")

        try:
            op = int(input("\nEnter operation choice (1-6): "))
            if op == 1:
                create_student()
            elif op == 2:
                print_student()
            elif op == 3:
                read_student()
            elif op == 4:
                remove_student()
            elif op == 5:
                csv_convert("student") # Routed explicitly
            elif op == 6:
                break
            else:
                print("Invalid choice, please select 1 to 6.")
        except ValueError:
            print("Please enter a valid number.")

if __name__ == "__main__":
    while True:
        print("\n=======================")
        print("   MAIN DATABASE HUB   ")
        print("=======================")
        print("1. Manage Employees")
        print("2. Manage Students")
        print("3. Exit Application")

        try:
            main_choice = int(input("\nSelect system (1-3): "))
            if main_choice == 1:
                employee_menu()
            elif main_choice == 2:
                student_menu()
            elif main_choice == 3:
                print("Exiting application...")
                break
            else:
                print("Invalid choice, select 1, 2, or 3.")
        except ValueError:
            print("Please enter a valid number.")
