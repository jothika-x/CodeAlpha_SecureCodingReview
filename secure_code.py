import sqlite3
import hashlib

conn = sqlite3.connect("secure_users.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS users (
    username TEXT,
    password TEXT
)
""")
conn.commit()

def hash_password(p):
    return hashlib.sha256(p.encode()).hexdigest()

def register():
    u = input("Username: ")
    p = input("Password: ")

    hp = hash_password(p)

    cur.execute("INSERT INTO users VALUES (?,?)", (u, hp))
    conn.commit()
    print("User registered securely")

def login():
    u = input("Username: ")
    p = input("Password: ")

    hp = hash_password(p)

    cur.execute("SELECT * FROM users WHERE username=? AND password=?", (u, hp))

    if cur.fetchone():
     print("Login successful")
    else:
     print("Login failed")

def admin_info():
    print("Admin credentials are handled securely")

while True:
    print("\n1.Register 2.Login 3. Admin Info 4.Exit")
    choice = input("Choice: ")

    if choice == "1":
     register()
    elif choice == "2":
     login()
    elif choice == "3":
     admin_info()
    elif choice  == "4":
     break
    else:
     print("Invalid choice")
