import csv
import os
import tkinter as tk
from tkinter import messagebox

# Define the filename where registration data will be saved
DATA_FILE = "student_registration.csv"

# Create the CSV file with headers if it doesn't exist yet
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["Full Name", "Email Address", "Phone Number", "Experience Level", "Programming Language"])

def submit_data():
    """Function to collect inputs and save them to the spreadsheet file."""
    name = entry_name.get().strip()
    email = entry_email.get().strip()
    phone = entry_phone.get().strip()
    experience = var_experience.get()
    language = entry_lang.get().strip()
    
    # Simple data validation check
    if name == "" or email == "" or phone == "":
        messagebox.showerror("Error", "Please fill in all required fields (Name, Email, and Phone).")
        return
        
    # Append the clean data row into our CSV spreadsheet
    with open(DATA_FILE, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([name, email, phone, experience, language])
        
    # Show confirmation window to the user
    messagebox.showinfo("Success", f"Registration complete for {name}!\nData saved to {DATA_FILE}")
    
    # Clear the text boxes for the next student entry
    entry_name.delete(0, tk.END)
    entry_email.delete(0, tk.END)
    entry_phone.delete(0, tk.END)
    entry_lang.delete(0, tk.END)
    var_experience.set("Beginner")

# ----------------------------------------------------
# VISUAL USER INTERFACE (GUI) CONFIGURATION
# ----------------------------------------------------
root = tk.Tk()
root.title("Data Analytics Master Class Registration")
root.geometry("450x400")
root.configure(bg="#f0f4f8")

# Title Label
lbl_title = tk.Label(root, text="Student Registration Form", font=("Arial", 16, "bold"), bg="#f0f4f8", fg="#1a365d")
lbl_title.pack(pady=15)

# Form Frame container
frame = tk.Frame(root, bg="#f0f4f8")
frame.pack(padx=20, pady=5, fill="both", expand=True)

# 1. Full Name Field
tk.Label(frame, text="Full Name *", font=("Arial", 10, "bold"), bg="#f0f4f8").grid(row=0, column=0, sticky="w", pady=5)
entry_name = tk.Entry(frame, font=("Arial", 10), width=30)
entry_name.grid(row=0, column=1, pady=5, padx=10)

# 2. Email Field
tk.Label(frame, text="Email Address *", font=("Arial", 10, "bold"), bg="#f0f4f8").grid(row=1, column=0, sticky="w", pady=5)
entry_email = tk.Entry(frame, font=("Arial", 10), width=30)
entry_email.grid(row=1, column=1, pady=5, padx=10)

# 3. Phone Number Field
tk.Label(frame, text="Phone Number *", font=("Arial", 10, "bold"), bg="#f0f4f8").grid(row=2, column=0, sticky="w", pady=5)
entry_phone = tk.Entry(frame, font=("Arial", 10), width=30)
entry_phone.grid(row=2, column=1, pady=5, padx=10)

# 4. Background Experience Level (Drop-down Option)
tk.Label(frame, text="Data Experience", font=("Arial", 10, "bold"), bg="#f0f4f8").grid(row=3, column=0, sticky="w", pady=5)
var_experience = tk.StringVar(value="Beginner")
drop_experience = tk.OptionMenu(frame, var_experience, "Beginner", "Intermediate", "Advanced")
drop_experience.config(font=("Arial", 9), width=25)
drop_experience.grid(row=3, column=1, pady=5, padx=10, sticky="w")

# 5. Preferred Coding Language/Tools Field
tk.Label(frame, text="Preferred Tools", font=("Arial", 10, "bold"), bg="#f0f4f8").grid(row=4, column=0, sticky="w", pady=5)
entry_lang = tk.Entry(frame, font=("Arial", 10), width=30)
entry_lang.insert(0, "Excel, Python")  # Default placeholder value
entry_lang.grid(row=4, column=1, pady=5, padx=10)

# 6. Submit Button Action
btn_submit = tk.Button(root, text="Register Student", font=("Arial", 11, "bold"), bg="#2b6cb0", fg="white", bd=0, padx=20, pady=8, command=submit_data)
btn_submit.pack(pady=20)

# Launch the desktop window frame
root.mainloop()
