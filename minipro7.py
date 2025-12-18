import sqlite3

# ---------------- DATABASE SETUP ----------------
conn = sqlite3.connect("grading_system7.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT,
    role TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    username TEXT UNIQUE,
    roll_no INTEGER
)
""")
cursor.execute("""
CREATE TABLE IF NOT EXISTS teachers (id INTEGER PRIMARY KEY AUTOINCREMENT,
name text,
subject text,
contact_no integer
)
""")


# cursor.execute("""ALTER TABLE students ADD COLUMN roll_no INTEGER""");
# cursor.execute("""
# CREATE TABLE IF NOT EXISTS grades (
#     id INTEGER PRIMARY KEY AUTOINCREMENT,
#     student_username TEXT,
#     subject TEXT,
#     marks INTEGER
# )
# """)

conn.commit()

# ---------------- REGISTER ----------------
def register():
    username = input("Enter username: ")
    password = input("Enter password: ")
    role = input("Role (teacher/student): ").lower()

    try:
        cursor.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
                       (username, password, role))
        conn.commit()
        print("Registration successful!\n")
    except:
        print("Username already exists!\n")

# ---------------- LOGIN ----------------
def login():
    username = input("Username: ")
    password = input("Password: ")

    cursor.execute("SELECT role FROM users WHERE username=? AND password=?",
                   (username, password))
    result = cursor.fetchone()

    if result:
        print("Login successful!\n")
        return result[0], username
    else:
        print("Invalid login!\n")
        return None, None

# ---------------- TEACHER FUNCTIONS ----------------
def add_student():
    name = input("Student name: ")
    username = input("Student username: ")
    roll_no = input("Student roll number: ")

    try:
        cursor.execute("INSERT INTO students (name, username,roll_no) VALUES (?, ?,?)",
                       (name, username,roll_no))


        conn.commit()
        print("Student added successfully!\n")
    except:
        print("Student username already exists!\n")


# def add_grade():
#     username = input("Student username: ")
#     subject = input("Subject: ")
#     marks = int(input("Marks: "))
#
#     cursor.execute("INSERT INTO grades (student_username, subject, marks) VALUES (?, ?, ?)",
#                    (username, subject, marks))
#     conn.commit()
#     print("Grade added successfully!\n")
cursor.execute("""
CREATE TABLE IF NOT EXISTS grades (id INTEGER PRIMARY KEY AUTOINCREMENT,
name text,
roll_no integer,
maths integer,
physics integer,
chemistry integer,
biology integer,
total integer,
grade text


);
""")


#cursor.execute("""ALTER TABLE grades ADD COLUMN grade INTEGER""");
# c.execute("""drop table addmark;""")
# cursor.execute("""ALTER TABLE grades ADD COLUMN TOTAL TEXT""");
# cursor.execute("""ALTER TABLE grades ADD COLUMN TOTAL_ TEXT""");
# cursor.execute("""ALTER TABLE grades DROP COLUMN TOTAL""") ;
conn.commit()
# def calculate_grade(total):
#     if total>=380:
#         return "A"
#     elif total>=350:
#         return "B"
#     elif total>=320:
#         return "C"
#     elif total>=280:
#         return "D"
#     else:
#         return "E"

def addgrade():

    name = input("Student name: ")
    roll_no = int(input("Enter the student roll no: "))
    maths=int(input("mathematics"))
    physics=int(input("physics: "))
    chemistry=int(input("chemistry: "))
    biology=int(input("biology: "))
    total=maths+physics+chemistry+biology
    if total>=350:
        grade="A"
    elif total>=250:
        grade="B"
    elif total>=150:
        grade="C"
    else:
        grade="D"
    print("your grade is "+grade)


    cursor.execute("""insert into grades ( name,roll_no,maths,physics,
    chemistry,biology,total,grade)VALUES(?,?,?,?,?,?,?,?);""",(name,roll_no,maths,physics,chemistry,biology,total,grade))
    print("Added successfully!\n")


    conn.commit()
# addgrade()



def view_all_students():
    cursor.execute("""
    SELECT * FROM grades""")
    records = cursor.fetchall()

    print("\n--- Student Grades ---")
    for r in records:
        print(f"""
        id: {r[0]} 
        name: {r[1]}
        roll_no: {r[2]}
        maths: {r[3]}
        physics: {r[4]} 
        chemistry: {r[5]}
        biology: {r[6]}
        total_: {r[7]}
        grade:{r[8]}""")
    print("...........................")
def delete_student():
    roll_no = int(input("Enter student roll number to delete: "))

    # Check if student exists
    cursor.execute("SELECT username FROM students WHERE roll_no=?", (roll_no,))
    result = cursor.fetchone()

    if not result:
        print("Student not found!\n")
        return

    username = result[0]

    # Delete from grades
    cursor.execute("DELETE FROM grades WHERE roll_no=?", (roll_no,))
    conn.commit()
    print("Student deleted successfully!\n")

def teacher_menu():
    while True:
        print("1. Add Student")
        print("2. Add Grade")
        print("3. View All Students")
        print("4. Delete Student")
        print("5. Logout")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            addgrade()
        elif choice == "3":
            view_all_students()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            break
        else:
            print("Invalid choice!\n")

# ---------------- STUDENT FUNCTIONS ----------------
def view_my_grades(roll_no):
    roll_no=int(roll_no)
    cursor.execute("SELECT *from grades WHERE roll_no=?",(roll_no,))
    marks = cursor.fetchall()
    if marks:
        print("\n--- My Grades ---")
        print("...................")
    for r in marks:
        print(f"""
        id: {r[0]}
        name: {r[1]}
        roll_no: {r[2]}
        maths: {r[3]}, physics: {r[4]}, chemistry: {r[5]},biology: {r[6]}
        total_: {r[7]}
        grade:{r[8]}""")
    print()
def teacher_details():
    teachers = [
        ("Ravi", "Maths", "9876543210"),
        ("Anita", "Physics", "9123456789"),
        ("Suresh", "Chemistry", "9988776655"),
        ("beena", "biology", "9988776655")
    ]

    cursor.executemany("""
        INSERT INTO teachers (name, subject, contact_no)
        VALUES (?, ?, ?)
        """, teachers)
    conn.commit()
    # cursor.execute("delete from teachers")
    # conn.commit()
    cursor.execute("""
        SELECT * FROM teachers""")
    teachers = cursor.fetchall()
    for teacher in teachers:
        print(teacher)





def student_menu(roll_no):

    while True:
        print("1. View My Grades")
        print("2.My Teachers")
        print("3. Logout")

        choice = input("Enter choice: ")

        if choice == "1":
            view_my_grades(roll_no)
        elif choice == "2":
            teacher_details()

        elif choice == "3":
            break
        else:
            print("Invalid choice!\n")

# ---------------- MAIN PROGRAM ----------------
while True:
    print("=== STUDENT GRADING SYSTEM ===")
    print("1. Register")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        register()
    elif choice == "2":
        role, username = login()
        if role == "teacher":
            teacher_menu()
        elif role == "student":

            cursor.execute("SELECT roll_no FROM students WHERE username=?", (username,))
            result = cursor.fetchone()

            if result:
                    roll_no = result[0]
                    student_menu(roll_no)
            else:
                print("Student record not found! Contact teacher.")

    elif choice == "3":
                print("Goodbye!")
                break
    else:
        print("Invalid choice!\n")

conn.close()