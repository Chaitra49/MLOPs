from sql import execute

def create_student():
    count_res = execute("SELECT COUNT(*) FROM student;", "student")
    if count_res and count_res[0][0] >= 5:
        print("\n Error: Database is full (Maximum 5 students allowed).")
        return

    try:
        stud_id = int(input("Enter Student ID: "))

        exists = execute(f"SELECT id FROM student WHERE id = {stud_id};", "student")
        if exists:
            print("Error: A student with this ID already exists.")
            return

        name = input("Enter Student Name: ")
        gpa = float(input("Enter Student GPA: "))
        major = input("Enter Student Major: ")
        fee = float(input("Enter Student Fee: "))

        query = f"INSERT INTO student (id, name, gpa, major, fee) VALUES ({stud_id}, '{name}', {gpa}, '{major}', {fee});"
        rows_affected = execute(query, "student")

        if rows_affected:
            print(" Student added to database successfully!")
    except ValueError:
        print("Invalid input type. Please verify data types.")


def print_student():
    print("\n--- Current Students ---")
    results = execute("SELECT id, name, gpa, major, fee FROM student;", "student")

    if not results:
        print("No student records found.")
        return

    for row in results:
        print(f"ID: {row[0]} | Name: {row[1]} | GPA: {row[2]} | Major: {row[3]} | Fee: ${row[4]:.2f}")


def remove_student():
    try:
        stud_id = int(input("Enter the Student ID to delete: "))
        query = f"DELETE FROM student WHERE id = {stud_id};"
        rows_affected = execute(query, "student")

        if rows_affected and rows_affected > 0:
            print(f" Student with ID {stud_id} successfully deleted.")
        else:
            print("Student ID not found.")
    except ValueError:
        print("Invalid ID input.")


def read_student():
    print("\n--- Search Student by ID ---")
    try:
        stud_id = int(input("Enter the Student ID to search: "))

        query = f"SELECT id, name, gpa, major, fee FROM student WHERE id = {stud_id};"
        result = execute(query, "student")

        if result:
            row = result[0]
            print("\nStudent Found:")
            print(f"ID:    {row[0]}")
            print(f"Name:  {row[1]}")
            print(f"GPA:   {row[2]}")
            print(f"Major: {row[3]}")
            print(f"Fee:   ${row[4]:.2f}")
        else:
            print(" No student found with that ID.")
    except ValueError:
        print("Invalid ID input. Please enter a valid integer.")
