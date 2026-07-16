from sql_connection import get_connection

# Added table_name here so it passes the target selection down the line
def execute(query, table_name="employee"):
    connection = get_connection(table_name)
    if connection is None:
        return None
    cursor = connection.cursor()
    try:
        cursor.execute(query)
        if query.strip().upper().startswith("SELECT"):
            result = cursor.fetchall()
        else:
            connection.commit()
            result = cursor.rowcount
        return result
    except Exception as e:
        print("SQL execute error:")
        print(e)
        return None
    finally:
        cursor.close()
        connection.close()
