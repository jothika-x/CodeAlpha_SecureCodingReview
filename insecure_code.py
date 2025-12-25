import sqlite3

conn = sqlite3.connect("users.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS users (
    username TEXT,
    password TEXT
)
""")
conn.commit()

ADMIN_USER = "admin"
ADMIN_PASS = "admin123"

def register():
    u = input("Username: ")
    p = input("Password: ")

    query =f"INSERT INTO users VALUES ('{u}','{p}')" 
    cur.execute(query)
    conn.commit()
    print("User registered")

def login():
    u = input("Username: ")
    p = input("Password: ")

    query = f"SELECT * FROM users WHERE username='{u}' AND password='{p}'"
    cur.execute(query)

    if cur.fetchone():
      print("Login successful")
    else:
      print("Login failed")

def admin_login():
    u = input("Admin username: ")
    p = input("Admin password: ")

    if u == ADMIN_USER and p == ADMIN_PASS:
      print("Admin logged in")
    else:
      print("Admin login failed")

while True:
    print("\n1.Register 2.Login 3.Admin Login 4.Exit")
    choice = input("Choice: ")

    if choice == "1":
      register()
    elif choice == "2":
      login()
    elif choice == "3":
      admin_login()
    elif choice == "4":
      break
    else:
      print("Invalid choice")

