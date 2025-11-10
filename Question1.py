import psycopg2

# Connect to PostgreSQL
conn = psycopg2.connect(
    host="localhost",
    database="Assignment-3-Question-1",
    user="postgres",
    password="postgres",
    port="5432"
)
cur = conn.cursor()

def getAllStudents():
    #Executes a select all query then prints all the rows from the result
    cur.execute("SELECT * FROM students;")
    for row in cur.fetchall():
        print(row)

def addStudent(first_name, last_name, email, enrollment_date):
    #executes the appropriate query replacing the values with the parameters
    cur.execute("""
        INSERT INTO students (first_name, last_name, email, enrollment_date)
        VALUES (%s, %s, %s, %s)
    """, (first_name, last_name, email, enrollment_date))
    conn.commit()

def updateStudentEmail(student_id, new_email):
    #Updates the email of the student using the parameters
    cur.execute("""
        UPDATE students SET email = %s WHERE student_id = %s
    """, (new_email, student_id))
    conn.commit()

def deleteStudent(student_id):
    #delets the student who has student_id
    cur.execute("DELETE FROM students WHERE student_id = %s", (student_id,))
    conn.commit()

# Example usage:
print("All students before changes:")
getAllStudents()

addStudent("Alice", "Brown", "alice.brown@example.com", "2023-09-03")
print("\nAll students after adding alice:")
getAllStudents()

updateStudentEmail(1, "john.new@example.com")
print("\nAll students after updating 1's email:")
getAllStudents()

deleteStudent(3)
print("\nAll students after deleting 3:")
getAllStudents()

cur.close()
conn.close()