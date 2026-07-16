import sqlite3


def get_connection(table_name="employee"):
    try:
        if table_name == "student":
            db_path = 'C:/Users/Student/PycharmProjects/PythonProject/workshop1/day1/student.db'
            create_table_query = """
                                 CREATE TABLE IF NOT EXISTS student
                                 (
                                     id    INTEGER PRIMARY KEY,
                                     name  TEXT NOT NULL,
                                     gpa   REAL NOT NULL,
                                     major TEXT NOT NULL,
                                     fee   REAL NOT NULL DEFAULT 0.0
                                 ); \
                                 """
        else:
            db_path = 'C:/Users/Student/PycharmProjects/PythonProject/workshop1/day1/employee.db'
            create_table_query = """
                                 CREATE TABLE IF NOT EXISTS employee
                                 (
                                     id         INTEGER PRIMARY KEY,
                                     name       TEXT NOT NULL,
                                     salary     REAL NOT NULL,
                                     department TEXT NOT NULL,
                                     experience TEXT NOT NULL DEFAULT 'None'
                                 ); \
                                 """

        connection = sqlite3.connect(db_path)
        cursor = connection.cursor()

        # --- AUTOMATED DATABASE SCHEMA MIGRATOR ---
        # This forcefully injects missing columns into old database files safely
        try:
            cursor.execute(create_table_query)
            connection.commit()

            if table_name == "student":
                try:
                    cursor.execute("ALTER TABLE student ADD COLUMN fee REAL NOT NULL DEFAULT 0.0;")
                    connection.commit()
                except sqlite3.OperationalError:
                    pass  # Column already exists, safe to ignore
            else:
                try:
                    cursor.execute("ALTER TABLE employee ADD COLUMN experience TEXT NOT NULL DEFAULT 'None';")
                    connection.commit()
                except sqlite3.OperationalError:
                    pass  # Column already exists, safe to ignore

        except Exception as migration_error:
            print(f"Migration notice: {migration_error}")

        cursor.close()
        return connection
    except Exception as e:
        print(f"Database connection error for {table_name}:")
        print(e)
        return None
