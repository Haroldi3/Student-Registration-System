import tkinter as tk
from tkinter import messagebox
import pymysql

# MySQL connection
connection = pymysql.connect(
    host='127.0.0.1',
    user='root',
    password='Coke6821',
    database='studentPortal',
    port=3306
)
cursor = connection.cursor()

# Register function
def register():
    sid = entry_id.get()
    firstName = entry_first.get()
    lastName = entry_last.get()
    address = entry_address.get()
    phone = entry_phone.get()
    email = entry_email.get()
    dob = entry_dob.get()

    query = """
    INSERT INTO Student (StudentID, FirstName, LastName, Address, PhoneNumber, Email, DateOfBirth)
    VALUES (%s, %s, %s, %s, %s, %s, %s)
    """
    try:
        cursor.execute(query, (sid, firstName, lastName, address, phone, email, dob))
        connection.commit()
        messagebox.showinfo("Success", "Registration complete.")
    except Exception as e:
        messagebox.showerror("Error", f"Registration failed: {e}")

# Login function
def login():
    sid = entry_id.get()
    email = entry_email.get()
    query = "SELECT * FROM Student WHERE StudentID = %s AND Email = %s"
    cursor.execute(query, (sid, email))
    result = cursor.fetchone()
    if result:
        messagebox.showinfo("Login", f"Welcome, {result[1]}!")
    else:
        messagebox.showerror("Login Failed", "Student ID or Email incorrect.")

# Update function
def update_student():
    sid = entry_id.get()
    address = entry_address.get()
    phone = entry_phone.get()
    email = entry_email.get()
    dob = entry_dob.get()

    query = """
    UPDATE Student
    SET Address = %s,
        PhoneNumber = %s,
        Email = %s,
        DateOfBirth = %s
    WHERE StudentID = %s
    """
    try:
        cursor.execute(query, (address, phone, email, dob, sid))
        connection.commit()
        messagebox.showinfo("Success", "Student info updated.")
    except Exception as e:
        messagebox.showerror("Error", f"Update failed: {e}")

# Delete function
def delete_student():
    sid = entry_id.get()
    query = "DELETE FROM Student WHERE StudentID = %s"
    try:
        cursor.execute(query, (sid,))
        connection.commit()
        messagebox.showinfo("Success", "Student record deleted.")
    except Exception as e:
        messagebox.showerror("Error", f"Delete failed: {e}")

# GUI layout
root = tk.Tk()
root.title("Student Portal")

tk.Label(root, text="Student ID").grid(row=0, column=0)
tk.Label(root, text="First Name").grid(row=1, column=0)
tk.Label(root, text="Last Name").grid(row=2, column=0)
tk.Label(root, text="Address").grid(row=3, column=0)
tk.Label(root, text="Phone Number").grid(row=4, column=0)
tk.Label(root, text="Email").grid(row=5, column=0)
tk.Label(root, text="Date of Birth (YYYY-MM-DD)").grid(row=6, column=0)

entry_id = tk.Entry(root)
entry_first = tk.Entry(root)
entry_last = tk.Entry(root)
entry_address = tk.Entry(root)
entry_phone = tk.Entry(root)
entry_email = tk.Entry(root)
entry_dob = tk.Entry(root)

entry_id.grid(row=0, column=1)
entry_first.grid(row=1, column=1)
entry_last.grid(row=2, column=1)
entry_address.grid(row=3, column=1)
entry_phone.grid(row=4, column=1)
entry_email.grid(row=5, column=1)
entry_dob.grid(row=6, column=1)

tk.Button(root, text="Register", command=register).grid(row=7, column=0, pady=10)
tk.Button(root, text="Login", command=login).grid(row=7, column=1, pady=10)
tk.Button(root, text="Update", command=update_student).grid(row=8, column=0, pady=10)
tk.Button(root, text="Delete", command=delete_student).grid(row=8, column=1, pady=10)

root.mainloop()

# Cleanup
cursor.close()
connection.close()
