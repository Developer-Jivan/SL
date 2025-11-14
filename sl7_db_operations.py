import mysql.connector
from mysql.connector import Error

# --- Database Configuration (UPDATE WITH YOUR INFO) ---
DB_CONFIG = {
    'host': 'localhost',
    'database': 'college_db',
    'user': 'root',
    'password': 'password@123'
}

def create_connection():
    """Connect to the MySQL database."""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        if conn.is_connected():
            print("✅ Connection to MySQL DB successful")
            return conn
    except Error as e:
        print(f"❌ The error '{e}' occurred")
        return None

def execute_query(connection, query, data=None):
    """Execute a single INSERT, DELETE, or UPDATE query."""
    cursor = connection.cursor()
    try:
        if data:
            cursor.execute(query, data)
        else:
            cursor.execute(query)
        connection.commit()
        print(f"  ➡️ Query executed successfully. Rows affected: {cursor.rowcount}")
    except Error as e:
        print(f"  ❌ Error executing query: '{e}'")

def fetch_records(connection, query):
    """Fetch and print results from a SELECT query."""
    cursor = connection.cursor()
    try:
        cursor.execute(query)
        # Fetch all results
        records = cursor.fetchall()
        print("\n--- Current Records in 'students' Table ---")
        # Print column names
        print([i[0] for i in cursor.description]) 
        # Print rows
        for row in records:
            print(row)
        print("------------------------------------------")
        return records
    except Error as e:
        print(f"  ❌ Error fetching data: '{e}'")
        return None

def add_student(connection, name, major):
    """Implement the 'Add' (INSERT) operation."""
    print(f"\n[ADD] Inserting student: {name}")
    insert_query = "INSERT INTO students (name, major) VALUES (%s, %s)"
    data = (name, major)
    execute_query(connection, insert_query, data)

def delete_student(connection, student_id):
    """Implement the 'Delete' operation."""
    print(f"\n[DELETE] Deleting student with ID: {student_id}")
    delete_query = "DELETE FROM students WHERE id = %s"
    data = (student_id,)
    execute_query(connection, delete_query, data)

def edit_student_major(connection, student_id, new_major):
    """Implement the 'Edit' (UPDATE) operation."""
    print(f"\n[EDIT] Updating student ID {student_id}'s major to: {new_major}")
    update_query = "UPDATE students SET major = %s WHERE id = %s"
    data = (new_major, student_id)
    execute_query(connection, update_query, data)

if __name__ == "__main__":
    # 1. Connect to the Database
    conn = create_connection()
    
    if conn:
        
        # 2. READ Operation (Initial State)
        fetch_records(conn, "SELECT id, name, major FROM students")

        # 3. ADD Operation (Create)
        add_student(conn, "Alice Johnson", "Computer Science")
        add_student(conn, "Bob Williams", "Physics")

        # 4. READ Operation
        records_after_add = fetch_records(conn, "SELECT id, name, major FROM students")
        
        if records_after_add:
            bob_id = records_after_add[-1][0] 
            alice_id = records_after_add[-2][0]

            # 5. EDIT Operation (Update)
            edit_student_major(conn, bob_id, "Astrophysics")
            
            # 6. READ Operation (After Edit)
            fetch_records(conn, "SELECT id, name, major FROM students")
            
            # 7. DELETE Operation 
            delete_student(conn, alice_id)

            # 8. READ Operation (Final State)
            fetch_records(conn, "SELECT id, name, major FROM students")

        # 9. Close the Connection
        conn.close()
        print("\nConnection closed.")
