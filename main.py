import tkinter as tk
import random
import string

# Function to generate password
def generate_password():
    length = 12  # You can also let user choose this
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    password_var.set(password)

# GUI Setup
root = tk.Tk()
root.title("Random Password Generator")
root.geometry("400x200")
root.resizable(False, False)

# Styling
root.configure(bg="lightblue")

# Label
label = tk.Label(root, text="Click to Generate Password", font=("Arial", 14), bg="lightblue")
label.pack(pady=10)

# Entry (Password Display)
password_var = tk.StringVar()
password_entry = tk.Entry(root, textvariable=password_var, font=("Arial", 14), width=30, justify='center')
password_entry.pack(pady=5)

# Generate Button
generate_btn = tk.Button(root, text="Generate", font=("Arial", 12), bg="dodgerblue", fg="white", command=generate_password)
generate_btn.pack(pady=10)

# Run the App
root.mainloop()
