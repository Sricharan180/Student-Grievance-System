# ================================
# main.py
# ================================

from user_auth import register_login
from complaint_module import raise_complaint
from admin_module import admin_response

print("===== STUDENT GRIEVANCE SYSTEM =====")

# Register/Login
register_login()

# Student Complaint
grievance_id = raise_complaint()

# Admin Response
admin_response(grievance_id)


# ================================
# user_auth.py
# ================================

import sqlite3


def register_login():
    conn = sqlite3.connect("grievance.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        username TEXT PRIMARY KEY,
        password TEXT
    )
    """)
    conn.commit()

    print("1. Register")
    print("2. Login")

    choice = input("Enter choice: ")

    if choice == "1":
        print("\n--- Register ---")
        username = input("Enter username: ")
        password = input("Enter password: ")

        try:
            cursor.execute("INSERT INTO users VALUES (?, ?)", (username, password))
            conn.commit()
            print("Registration successful!")
        except:
            print("Username already exists!")

    elif choice == "2":
        print("\n--- Login ---")
        username = input("Enter username: ")
        password = input("Enter password: ")

        cursor.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, password)
        )
        user = cursor.fetchone()

        if user:
            print("Login successful!")
        else:
            print("Invalid credentials!")
            exit()

    else:
        print("Invalid choice!")
        exit()

    conn.close()


# ================================
# complaint_module.py
# ================================

import random


def raise_complaint():
    print("\n===== RAISE COMPLAINT =====")

    student_name = input("Enter Student Name: ")
    student_id = input("Enter Student ID: ")
    department = input("Enter Department: ")
    grievance_type = input("Enter Grievance Type: ")
    grievance_desc = input("Enter Grievance Description: ")

    grievance_id = "G" + str(random.randint(1000, 9999))

    print("\nGrievance Submitted Successfully!")
    print("-----------------------------------")
    print("Grievance ID   :", grievance_id)
    print("Student Name   :", student_name)
    print("Department     :", department)
    print("Grievance Type :", grievance_type)
    print("Status         : Pending")

    return grievance_id


# ================================
# admin_module.py
# ================================


def admin_response(grievance_id):
    print("\n===== ADMIN RESPONSE =====")

    admin_gid = input("Enter Grievance ID: ")

    if admin_gid == grievance_id:
        action_taken = input("Enter Action Taken: ")
        status_update = input(
            "Enter Status Update (In Progress / Resolved): "
        )

        print("\n===== FINAL STATUS =====")
        print("----------------------------------------")
        print("Grievance ID :", grievance_id)
        print("Status       :", status_update)
        print("Response     :", action_taken)

    else:
        print("Invalid Grievance ID")
