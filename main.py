import sqlite3
import os

def starting_program():
    print ("="*60)
    print ("SQL with Python")
    print ("="*60)

def create_database():
    if os.path.exists("student.db"):
        os.remove("student.db")
    
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()
    return conn,cursor

def create_tables(cursor):
    cursor.execute('''
    CREATE TABLE Students (
                   id INTEGER PRIMARY KEY,
                   name VARCHAR(250) NOT NULL,
                   age INTEGER,
                   email VARCHAR UNIQUE,
                   city VARCHAR(250)
                   )
    ''')
    cursor.execute('''
    CREATE TABLE Courses (
                   id INTEGER PRIMARY KEY,
                   course_name VARCHAR(250) NOT NULL,
                   instructor TEXT,
                   credits INTEGER
                   )
    ''')

def insert_sample_data(cursor):
    students = [(1, 'Alice Johnson', 20, 'alice@gmail.com', 'New York'),
                (2, 'Bob Smith', 19, 'bob@gmail.com', 'Chicago'),
                (3, 'Carol White', 21, 'carol@gmail.com', 'Boston'),
                (4, 'David Brown', 20, 'david@gmail.com', 'New York'),
                (5, 'Emma Davis', 22, 'emma@gmail.com', 'Seattle')
    ]
    cursor.executemany("INSERT INTO Students VALUES (?,?,?,?,?)",students)

    courses = [
        (1, 'Python Programming', 'Dr. Anderson', 3),
        (2, 'Web Development', 'Prof. Wilson', 4),
        (3, 'Data Science', 'Dr. Taylor', 3),
        (4, 'Mobile Apps', 'Prof. Garcia', 2)
    ]

    cursor.executemany("INSERT INTO Courses VALUES (?,?,?,?)", courses)

def basic_sql_operations (cursor):
    #SELECT ALL
    print (f"-"*20,"SELECTED ALL",f"-"*20)
    cursor.execute("SELECT * FROM Students")
    records = cursor.fetchall()
    for row in records:
        print(f"ID: {row[0]}, Name: {row[1]}, Age: {row[2]}, E-mail: {row[3]}, City: {row[4]}")
    
    #SELECT COLUMN
    print (f"-"*20,"SELECTED COLUMNS",f"-"*20)
    cursor.execute("SELECT name,age FROM Students")
    records = cursor.fetchall()
    for row in records:
        print(f"Name: {row[0]}, Age: {row[1]}")
    
    #WHERE clause
    print (f"-"*20,"WHERE AGE = 20",f"-"*20)
    cursor.execute("SELECT * FROM Students WHERE age =20")
    records = cursor.fetchall()
    for row in records:
        print(f"ID: {row[0]}, Name: {row[1]}, Age: {row[2]}, E-mail: {row[3]}, City: {row[4]}")

    #WHERE with stirng
    print (f"-"*20,"WHERE City = New York",f"-"*20)
    cursor.execute("SELECT * FROM Students WHERE city = 'New York'")
    records = cursor.fetchall()
    for row in records:
        print(f"ID: {row[0]}, Name: {row[1]}, Age: {row[2]}, E-mail: {row[3]}, City: {row[4]}")

    #ORDER BY
    print (f"-"*20,"ORDER BY AGE",f"-"*20)
    cursor.execute("SELECT * FROM Students ORDER BY age")
    records = cursor.fetchall()
    for row in records:
        print(f"ID: {row[0]}, Name: {row[1]}, Age: {row[2]}, E-mail: {row[3]}, City: {row[4]}")

    #LIMIT
    print (f"-"*20,"LIMIT by 3",f"-"*20)
    cursor.execute("SELECT * FROM Students LIMIT 3")
    records = cursor.fetchall()
    for row in records:
        print(f"ID: {row[0]}, Name: {row[1]}, Age: {row[2]}, E-mail: {row[3]}, City: {row[4]}")

def sql_update_delete_insert_operations(conn,cursor):
    #1 Insert
    cursor.execute("INSERT INTO Students VALUES (6,'Frank Miller',23,'frank@gmail.com','Miami')")
    conn.commit()

    #2 Update
    cursor.execute("UPDATE Students SET age = 24 WHERE id = 6")
    conn.commit()

    #3 Delete
    cursor.execute("DELETE FROM Students WHERE id=6")
    conn.commit()

def aggregate_functions(cursor):
    #1 Count
    print (f"-"*20,"Aggregate functions COUNT",f"-"*20)
    cursor.execute("SELECT COUNT(*) FROM Students")
    result = cursor.fetchall()
    print (f"Students Data Count: {result[0][0]}")

    #2 Average
    print (f"-"*20,"Aggregate functions AVERAGE",f"-"*20)
    cursor.execute("SELECT AVG(age) FROM Students")
    result = cursor.fetchall()
    print (f"Students Average Age: {result[0][0]}")

    #3 Max - Min
    print (f"-"*20,"Aggregate functions MAX-MIN",f"-"*20)
    cursor.execute("SELECT MAX(age), MIN(age) FROM Students")
    result = cursor.fetchall()
    print (f"Students Max Age: {result[0][0]} | Students Min Age: {result[0][1]}")

    #4 GROUP BY
    print (f"-"*20,"Aggregate functions Group By",f"-"*20)
    cursor.execute("SELECT city, COUNT(*) FROM Students GROUP BY city")
    result = cursor.fetchall()
    for i in result:
        print(f"{i[0]} : {i[1]}")

def allCourses_info(cursor):
    # Bütün kursların bilgileri
    print (f"-"*20,"All courses info",f"-"*20)
    cursor.execute("SELECT * FROM Courses")
    records = cursor.fetchall()
    for row in records:
        print(f"ID: {row[0]}, Cours Name: {row[1]}, Instructor: {row[2]}, Credits: {row[3]}")

def instructorAndCourse_info(cursor):
    # Sadece eğitmenlerin ismini ve ders ismi bilgilerini getirin
    print (f"-"*20,"Courses & Instructors",f"-"*20)
    cursor.execute("SELECT course_name,instructor FROM Courses")
    records = cursor.fetchall()
    for row in records:
        print(f"Course Name: {row[0]}, Instructur: {row[1]}")

def getStudentsByAge(cursor):
    # Sadece 21 yaşındaki öğrencileri getirin
    print (f"-"*20,"Get Students By Age Input",f"-"*20)
    while True:
        value = input("Please enter Age: ")
        try:
            age = int(value)
            cursor.execute("SELECT * FROM Students WHERE age = ?",(age,))
            records = cursor.fetchall()
            for row in records:
                print(f"ID: {row[0]}, Name: {row[1]}, Age: {row[2]}, E-mail: {row[3]}, City: {row[4]}")
            break
        except ValueError:
            print("Please enter the age as integer")
 
def getStudentsByWhereTheyLive(cursor):
    #Sadece Chicago'da yaşayan öğrencileri getirin
    print (f"-"*20,"Get Students By Where They Live",f"-"*20)
    while True:
        value = input("Please enter City: ")
        cursor.execute("SELECT * FROM Students WHERE city = ?",(value,))
        records = cursor.fetchall()
        if len(records) == 0 :
            print ("No students found")
            return
        else:
            for row in records:
                print(f"ID: {row[0]}, Name: {row[1]}, Age: {row[2]}, E-mail: {row[3]}, City: {row[4]}")

def getCoursesByInstructor(cursor):
    #Sadece 'Dr. Anderson' tarafından verilen dersleri getirin
    print (f"-"*20,"Get Courses By Instructor",f"-"*20)
    value = input("Please enter Instructor: ")
    cursor.execute("SELECT * FROM Courses WHERE instructor = ?",(value,))
    records = cursor.fetchall()
    if len(records) == 0 :
        print ("No course found")
        return
    else:
        for row in records:
            print (f"ID: {row[0]}, Cours Name: {row[1]}, Instructor: {row[2]}, Credits: {row[3]}")


def main ():
    conn,cursor = create_database()
    
    try:
        create_tables(cursor)
        insert_sample_data(cursor)
        sql_update_delete_insert_operations(conn,cursor)
        basic_sql_operations(cursor)
        aggregate_functions(cursor)
        conn.commit()
    except sqlite3.Error as e:
        print (e)
    finally :
        conn.close()

def answer():
    conn, cursor = create_database()
    try:
        create_tables(cursor)
        insert_sample_data(cursor)
        allCourses_info(cursor)
        instructorAndCourse_info(cursor)
        getStudentsByAge(cursor)
        getStudentsByWhereTheyLive(cursor)
        getCoursesByInstructor(cursor)
    except sqlite3.Error as e:
        print (e)
    finally:
        conn.close()


if __name__ == "__main__":
    starting_program()
    answer()



