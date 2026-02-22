import tkinter as tk
from tkinter import messagebox
import register
import subprocess

# Function to register student
def register_gui():
    student_id = entry_id.get()
    student_name = entry_name.get()

    if student_id == "" or student_name == "":
        messagebox.showerror("Error", "Please fill all fields")
    else:
        register.register_student(student_id, student_name)

# Function to train model
def train_model():
    subprocess.run(["python", "train.py"])

# Function to mark attendance
def mark_attendance():
    subprocess.run(["python", "attendance.py"])

# GUI Window
root = tk.Tk()
root.title("Face Attendance System")
root.geometry("400x300")

tk.Label(root, text="Student ID").pack(pady=5)
entry_id = tk.Entry(root)
entry_id.pack(pady=5)

tk.Label(root, text="Student Name").pack(pady=5)
entry_name = tk.Entry(root)
entry_name.pack(pady=5)

tk.Button(root, text="Register Student", command=register_gui).pack(pady=10)
tk.Button(root, text="Train Model", command=train_model).pack(pady=5)
tk.Button(root, text="Mark Attendance", command=mark_attendance).pack(pady=5)

root.mainloop()