# 🔐 Secure Coding Review – Python Application

##  Description
Secure Coding Review of a Python authentication system demonstrating vulnerability identification, static analysis using Bandit, and remediation through secure coding practices.

---

##  Objective
- Perform a secure code review on a Python application
- Identify vulnerabilities through manual inspection
- Analyze code using a static analysis tool
- Fix vulnerabilities using secure coding best practices
- Document findings and remediation steps

---

##  Tools & Environment
- Programming Language: Python
- Database: SQLite
- Operating System: Kali Linux (WSL)
- Static Analysis Tool: Bandit
  
---

##  Project Structure
CodeAlpha_SecureCodingReview/
└── insecure_code.py
└── secure_code.py
└── README.md

---

##  Commands Used
The following commands were used to create the project, run the applications, and perform static security analysis:

mkdir CodeAlpha_SecureCodingReview  
Creates a new directory for the project.

cd CodeAlpha_SecureCodingReview  
Moves into the project directory.

nano insecure_code.py  
Creates and edits the insecure Python application.

python3 insecure_code.py  
Runs the insecure application.

bandit insecure_code.py  
Analyzes the insecure code for security vulnerabilities.

nano secure_code.py  
Creates and edits the secure Python application.

python3 secure_code.py  
Runs the secure application.

bandit secure_code.py  
Analyzes the secure code to confirm vulnerabilities are fixed.

---

##  Vulnerabilities Identified
- SQL Injection
- Hardcoded credentials
- Plain text password storage

---

##  Security Fixes Applied
- Parameterized SQL queries
- Password hashing (SHA-256)
- Removal of hardcoded credentials

---
