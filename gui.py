import sys
import os

import tkinter as tk
from tkinter import messagebox
from core import MiniCrypt

def generate_action():
    try:
        # 1. Get seed from user input
        user_input = entry_seed.get()
        if not user_input.isdigit():
            messagebox.showwarning("Input Error", "Please enter a large number (digits only).")
            return

        # 2. Use your MiniCrypt library
        seed_list = [int(user_input)]
        vault = MiniCrypt(seed_data=seed_list)
        key = vault.derive_private_key()

        # 3. Display the result
        text_result.delete(1.0, tk.END)
        text_result.insert(tk.END, str(key))
        
    except Exception as e:
        messagebox.showerror("System Error", f"An error occurred: {e}")

# --- Setup the Window ---
root = tk.Tk()
root.title(f"MiniCrypt Tool - v1.1.0")
root.geometry("500x400")

# Label
label = tk.Label(root, text="Enter your Seed Number:", font=("Arial", 10, "bold"))
label.pack(pady=10)

# Input field
entry_seed = tk.Entry(root, width=40)
entry_seed.insert(0, "23458685094889984744") # Your original number
entry_seed.pack(pady=5)

# Button
btn = tk.Button(root, text="Generate Secure Key", command=generate_action, bg="green", fg="white", font=("Arial", 10, "bold"))
btn.pack(pady=20)

# Result Box
label_res = tk.Label(root, text="Derived Private Key:")
label_res.pack()
text_result = tk.Text(root, height=8, width=50, font=("Courier", 9))
text_result.pack(pady=10)

root.mainloop()