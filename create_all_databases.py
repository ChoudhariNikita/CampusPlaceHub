import sqlite3
import os

# ---------------------------
# Folder Setup
# ---------------------------

# Get current script directory (same as where this file lives)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Folder for all database files
DB_FOLDER = os.path.join(BASE_DIR, "databases")

# Create folder if it doesn’t exist
os.makedirs(DB_FOLDER, exist_ok=True)

def db_path(filename):
    """Helper to get full path of a .db file inside the databases folder"""
    return os.path.join(DB_FOLDER, filename)

# ---------------------------
# Database Creation Functions
# ---------------------------

def create_users_db():
    con = sqlite3.connect(db_path("users.db"))
    print("[users.db] Database opened successfully")
    con.execute("""
        CREATE TABLE IF NOT EXISTS Users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            password TEXT NOT NULL,
            email TEXT NOT NULL
        )
    """)
    con.commit()
    con.close()
    print("[users.db] Table created successfully\n")


def create_admin_db():
    con = sqlite3.connect(db_path("admin.db"))
    print("[admin.db] Database opened successfully")
    con.execute("""
        CREATE TABLE IF NOT EXISTS Admin (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            password TEXT NOT NULL,
            email TEXT NOT NULL
        )
    """)

    cur = con.cursor()
    cur.execute("SELECT * FROM Admin WHERE username='admin'")
    if not cur.fetchone():
        con.execute("""
            INSERT INTO Admin (username, password, email)
            VALUES ('admin', 'gppadmin@123', 'gppune@123')
        """)
        print("[admin.db] Default admin inserted")
    else:
        print("[admin.db] Default admin already exists")

    con.commit()
    con.close()
    print("[admin.db] Table created successfully\n")


def create_student_db():
    con = sqlite3.connect(db_path("student.db"))
    print("[student.db] Database opened successfully")
    con.execute("""
        CREATE TABLE IF NOT EXISTS student (
            stud_enroll INTEGER PRIMARY KEY,
            stud_name TEXT UNIQUE NOT NULL,
            birth_date DATE NOT NULL,
            stud_gender TEXT NOT NULL,
            stud_address TEXT NOT NULL,
            stud_branch TEXT NOT NULL,
            stud_branch_code INTEGER NOT NULL,
            stud_marks INTEGER NOT NULL,
            stud_back_sub INTEGER NOT NULL,
            stud_in_comp TEXT NOT NULL
        )
    """)
    con.commit()
    con.close()
    print("[student.db] Table created successfully\n")


def create_recruit_db():
    con = sqlite3.connect(db_path("recruit.db"))
    print("[recruit.db] Database opened successfully")
    con.execute("""
        CREATE TABLE IF NOT EXISTS recruit (
            comp_id INTEGER PRIMARY KEY AUTOINCREMENT,
            comp_name TEXT UNIQUE NOT NULL,
            recruiter_name TEXT NOT NULL,
            recruit_date DATE NOT NULL,
            selected_stud INTEGER NOT NULL,
            comp_website TEXT NOT NULL
        )
    """)
    con.commit()
    con.close()
    print("[recruit.db] Table created successfully\n")


def create_notice_db():
    con = sqlite3.connect(db_path("notice.db"))
    print("[notice.db] Database opened successfully")
    con.execute("""
        CREATE TABLE IF NOT EXISTS notice (
            notice_id INTEGER PRIMARY KEY AUTOINCREMENT,
            notice_title TEXT UNIQUE NOT NULL,
            notice_name TEXT UNIQUE NOT NULL,
            notice_date DATE NOT NULL
        )
    """)
    con.commit()
    con.close()
    print("[notice.db] Table created successfully\n")


def create_events_db():
    con = sqlite3.connect(db_path("events.db"))
    print("[events.db] Database opened successfully")
    con.execute("""
        CREATE TABLE IF NOT EXISTS event (
            event_id INTEGER PRIMARY KEY AUTOINCREMENT,
            event_title TEXT UNIQUE NOT NULL,
            event_name TEXT UNIQUE NOT NULL,
            event_date DATE NOT NULL
        )
    """)
    con.commit()
    con.close()
    print("[events.db] Table created successfully\n")


def create_company_db():
    con = sqlite3.connect(db_path("company.db"))
    print("[company.db] Database opened successfully")
    con.execute("""
        CREATE TABLE IF NOT EXISTS Company (
            comp_id INTEGER PRIMARY KEY AUTOINCREMENT,
            comp_name TEXT UNIQUE NOT NULL,
            comp_joined_date DATE NOT NULL,
            comp_turnover REAL,
            comp_website TEXT NOT NULL
        )
    """)
    con.commit()
    con.close()
    print("[company.db] Table created successfully\n")


# ---------------------------
# Run all database creators
# ---------------------------

if __name__ == "__main__":
    print("🚀 Starting database creation in 'databases/' folder...\n")
    create_users_db()
    create_admin_db()
    create_student_db()
    create_recruit_db()
    create_notice_db()
    create_events_db()
    create_company_db()
    print("✅ All databases and tables created successfully inside 'databases/' folder!")
