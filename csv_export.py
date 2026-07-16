import csv
from sql import execute
import os


def csv_convert(target_system="employee"):
    print(f"CSV export started for {target_system}...")

    try:
        os.makedirs('csv', exist_ok=True)

        if target_system == "student":
            data = execute("SELECT id, name, gpa, major, fee FROM student;", "student")
            file_path = os.path.abspath('csv/students.csv')
            headers = ["Student ID", "Student Name", "GPA", "Major", "Fee"]
        else:
            data = execute("SELECT id, name, salary, department, experience FROM employee;", "employee")
            file_path = os.path.abspath('csv/employees.csv')
            headers = ["Employee ID", "Employee Name", "Salary", "Department", "Experience"]

        if not data:
            print(f"No {target_system} records found to export.")
            return

        with open(file_path, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(headers)
            for row in data:
                writer.writerow([row[0], row[1], row[2], row[3], row[4]])

        print(f"SUCCESS! File explicitly written to:\n {file_path}")

    except Exception as e:
        print(f" System File Error: {e}")