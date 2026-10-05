import tkinter as tk
from tkinter import messagebox
import string
import secrets
import pyperclip


# Generate password
def generate_password():
    try:
        length = int(length_var.get())

        if length < 8:
            messagebox.showerror(
                "Invalid Length",
                "Password length must be at least 8."
            )
            return

        # Character sets
        uppercase = string.ascii_uppercase
        lowercase = string.ascii_lowercase
        numbers = string.digits
        symbols = string.punctuation

        # Remove ambiguous characters if selected
        if exclude_ambiguous_var.get():
            ambiguous = "0Ol1"

            uppercase = "".join(
                char for char in uppercase
                if char not in ambiguous
            )

            lowercase = "".join(
                char for char in lowercase
                if char not in ambiguous
            )

            numbers = "".join(
                char for char in numbers
                if char not in ambiguous
            )

        # Selected character types
        selected_sets = []

        if uppercase_var.get():
            selected_sets.append(uppercase)

        if lowercase_var.get():
            selected_sets.append(lowercase)

        if numbers_var.get():
            selected_sets.append(numbers)

        if symbols_var.get():
            selected_sets.append(symbols)

        # At least 2 character types required
        if len(selected_sets) < 2:
            messagebox.showerror(
                "Character Types",
                "Please select at least 2 character types."
            )
            return

        # Combine selected characters
        all_characters = "".join(selected_sets)

        password_chars = []

        # Guarantee at least one character
        # from every selected type
        for character_set in selected_sets:
            password_chars.append(
                secrets.choice(character_set)
            )

        # Fill remaining length
        while len(password_chars) < length:
            password_chars.append(
                secrets.choice(all_characters)
            )

        # Secure shuffle
        for i in range(len(password_chars) - 1, 0, -1):
            j = secrets.randbelow(i + 1)

            password_chars[i], password_chars[j] = (
                password_chars[j],
                password_chars[i]
            )

        password = "".join(password_chars)

        # Display password
        password_entry.delete(0, tk.END)
        password_entry.insert(0, password)

        # Calculate strength
        calculate_strength(password)

        # Enable copy button
        copy_button.config(state=tk.NORMAL)

        # Add password to history
        history_list.insert(tk.END, password)

        # Keep only last 5 passwords
        if history_list.size() > 5:
            history_list.delete(0)

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter a valid password length."
        )


# Calculate password strength
def calculate_strength(password):
    score = 0

    if len(password) >= 12:
        score += 1

    if any(char.isupper() for char in password):
        score += 1

    if any(char.islower() for char in password):
        score += 1

    if any(char.isdigit() for char in password):
        score += 1

    if any(char in string.punctuation for char in password):
        score += 1

    if score <= 2:
        strength_label.config(text="Strength: Weak")

    elif score <= 4:
        strength_label.config(text="Strength: Medium")

    else:
        strength_label.config(text="Strength: Strong")


# Copy password
def copy_password():
    password = password_entry.get()

    if password:
        pyperclip.copy(password)

        messagebox.showinfo(
            "Copied",
            "Password copied to clipboard."
        )


# Main window
root = tk.Tk()

root.title("Secure Password Generator")
root.geometry("550x650")
root.resizable(False, False)


# Title
title_label = tk.Label(
    root,
    text="Secure Password Generator",
    font=("Arial", 20, "bold")
)

title_label.pack(pady=20)


# Password length
length_label = tk.Label(
    root,
    text="Password Length:",
    font=("Arial", 12)
)

length_label.pack()


length_var = tk.StringVar(value="12")


length_entry = tk.Entry(
    root,
    textvariable=length_var,
    width=10,
    font=("Arial", 12)
)

length_entry.pack(pady=5)


# Character type variables
uppercase_var = tk.BooleanVar(value=True)
lowercase_var = tk.BooleanVar(value=True)
numbers_var = tk.BooleanVar(value=True)
symbols_var = tk.BooleanVar(value=True)

exclude_ambiguous_var = tk.BooleanVar(value=False)


# Character type checkboxes
tk.Checkbutton(
    root,
    text="Uppercase (A-Z)",
    variable=uppercase_var
).pack(anchor="w", padx=150)


tk.Checkbutton(
    root,
    text="Lowercase (a-z)",
    variable=lowercase_var
).pack(anchor="w", padx=150)


tk.Checkbutton(
    root,
    text="Numbers (0-9)",
    variable=numbers_var
).pack(anchor="w", padx=150)


tk.Checkbutton(
    root,
    text="Symbols (!@#$)",
    variable=symbols_var
).pack(anchor="w", padx=150)


# Ambiguous character option
tk.Checkbutton(
    root,
    text="Exclude ambiguous characters (0, O, l, 1)",
    variable=exclude_ambiguous_var
).pack(pady=5)


# Generate button
generate_button = tk.Button(
    root,
    text="Generate Password",
    command=generate_password,
    font=("Arial", 12, "bold")
)

generate_button.pack(pady=15)


# Password display
password_entry = tk.Entry(
    root,
    width=40,
    font=("Arial", 13)
)

password_entry.pack(pady=5)


# Strength
strength_label = tk.Label(
    root,
    text="Strength: -",
    font=("Arial", 12, "bold")
)

strength_label.pack(pady=10)


# Copy button
copy_button = tk.Button(
    root,
    text="Copy Password",
    command=copy_password,
    state=tk.DISABLED
)

copy_button.pack(pady=5)


# History
history_label = tk.Label(
    root,
    text="Session History - Last 5",
    font=("Arial", 12, "bold")
)

history_label.pack(pady=10)


history_list = tk.Listbox(
    root,
    width=50,
    height=5
)

history_list.pack()


# Start application
root.mainloop()