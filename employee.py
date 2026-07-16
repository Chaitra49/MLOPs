from sql import execute
from csv_export import csv_convert

def create_employee():
    # Keep original limit check
    count_res = execute("SELECT COUNT(*) FROM employee;")
    if count_res and count_res[0][0] >= 5:
        print("\nError: Database is full (Maximum 5 employees allowed).")
        return

    try:
        emp_id = int(input("Enter your ID: "))

        # Check if ID already exists
        exists = execute(f"SELECT id FROM employee WHERE id = {emp_id};")
        if exists:
            print("Error: An employee with this ID already exists.")
            return

        name = input("Enter your name: ")
        salary = float(input("Enter your salary: "))
        department = input("Enter your department: ")
        experience = input("Enter your experience: ")

        # Explicitly structured insert query
        query = f"INSERT INTO employee (id, name, salary, department, experience) VALUES ({emp_id}, '{name}', {salary}, '{department}', '{experience}');"
        rows_affected = execute(query)

        if rows_affected:
            print("Employee added to database successfully!")
    except ValueError:
        print("Invalid input type. Please verify numbers.")


def print_employee():
    print("\n--- Current Employees ---")
    # Explicitly pull named columns to guarantee index mapping order
    results = execute("SELECT id, name, salary, department, experience FROM employee;")

    if not results:
        print("No employee records found.")
        return

    for row in results:
        print(f"ID: {row[0]} | Name: {row[1]} | Salary: {row[2]} | Dept: {row[3]} | Experience: {row[4]}")


def remove_employee():
    try:
        emp_id = int(input("Enter the Employee ID to delete: "))
        query = f"DELETE FROM employee WHERE id = {emp_id};"
        rows_affected = execute(query)

        if rows_affected and rows_affected > 0:
            print(f"Employee with ID {emp_id} successfully deleted.")
        else:
            print("Employee ID not found.")
    except ValueError:
        print("Invalid ID input.")


def read_employee():
    print("\n--- Search Employee by ID ---")
    try:
        emp_id = int(input("Enter the Employee ID to search: "))

        # Explicitly map matching columns
        query = f"SELECT id, name, salary, department, experience FROM employee WHERE id = {emp_id};"
        result = execute(query)

        if result:
            row = result[0]
            print("\nEmployee Found:")
            print(f"ID:         {row[0]}")
            print(f"Name:       {row[1]}")
            print(f"Salary:     {row[2]}")
            print(f"Department: {row[3]}")
            print(f"Experience: {row[4]}")
        else:
            print("No employee found with that ID.")

    except ValueError:
        print("Invalid ID input. Please enter a valid integer.")
