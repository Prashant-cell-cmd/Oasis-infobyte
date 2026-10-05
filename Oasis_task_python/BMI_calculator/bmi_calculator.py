import tkinter as tk
import sqlite3
import matplotlib.pyplot as plt
from datetime import datetime


# ---------------- DATABASE ----------------

conn = sqlite3.connect("bmi_database.db")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS bmi_records (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        weight REAL,
        height REAL,
        bmi REAL,
        category TEXT,
        date_time TEXT
    )
""")

conn.commit()


# ---------------- CALCULATE BMI ----------------

def calculate_bmi():
    try:
        name = name_entry.get().strip()
        weight = float(weight_entry.get())
        height = float(height_entry.get())

        if not name:
            result_label.config(
                text="Please enter your name",
                fg="red"
            )
            return

        if weight <= 0 or height <= 0:
            result_label.config(
                text="Weight and height must be positive",
                fg="red"
            )
            return

        bmi = weight / (height * height)

        if bmi < 18.5:
            category = "Underweight"
            result_color = "blue"

        elif bmi < 25:
            category = "Normal"
            result_color = "green"

        elif bmi < 30:
            category = "Overweight"
            result_color = "orange"

        else:
            category = "Obese"
            result_color = "red"

        # Display result
        result_label.config(
            text=f"BMI: {bmi:.2f}\nCategory: {category}",
            fg=result_color
        )

        # Get current date and time
        date_time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

        # Save to database
        try:
            cursor.execute("""
                INSERT INTO bmi_records (name, weight, height, bmi, category, date_time)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (name, weight, height, bmi, category, date_time))

            conn.commit()

        except sqlite3.Error as error:
            result_label.config(
                text=f"Database error: {error}",
                fg="red"
            )

    except ValueError:
        result_label.config(
            text="Please enter valid numbers",
            fg="red"
        )


# ---------------- VIEW HISTORY ----------------

def view_history():

    history_window = tk.Toplevel(root)

    history_window.title("BMI History")
    history_window.geometry("650x400")

    title = tk.Label(
        history_window,
        text="BMI History",
        font=("Arial", 18, "bold")
    )

    title.pack(pady=15)

    try:
        cursor.execute("""
            SELECT * FROM bmi_records
            ORDER BY id DESC
        """)

        records = cursor.fetchall()

    except sqlite3.Error as error:
        tk.Label(
            history_window,
            text=f"Database error: {error}",
            font=("Arial", 12),
            fg="red"
        ).pack(pady=20)

        return

    if not records:

        tk.Label(
            history_window,
            text="No BMI records found.",
            font=("Arial", 12)
        ).pack(pady=20)

        return

    for record in records:

        record_text = (
            f"ID: {record[0]} | "
            f"Name: {record[1]} | "
            f"Weight: {record[2]} kg | "
            f"Height: {record[3]} m | "
            f"BMI: {record[4]:.2f} | "
            f"{record[5]}"
            f"{record[6]}"
        )

        tk.Label(
            history_window,
            text=record_text,
            font=("Arial", 10)
        ).pack(pady=5)


# ---------------- BMI GRAPH ----------------

def show_bmi_graph():

    try:
        cursor.execute("""
            SELECT date_time, bmi FROM bmi_records
            ORDER BY id ASC
        """)

        records = cursor.fetchall()

    except sqlite3.Error as error:
        result_label.config(
            text=f"Database error: {error}",
            fg="red"
        )
        return

    if not records:
        result_label.config(
            text="No records available for graph",
            fg="red"
        )
        return

    # Get date/time and BMI values
    dates = [record[0] for record in records]
    bmi_values = [record[1] for record in records]

    # Create graph
    plt.figure(figsize=(8, 5))

    plt.plot(
        dates,
        bmi_values,
        marker="o"
    )

    plt.title("BMI Trend Over Time")
    plt.xlabel("Date and Time")
    plt.ylabel("BMI")

    plt.xticks(rotation=45)

    plt.grid(True)

    plt.tight_layout()

    plt.show()

    if not records:

        result_label.config(
            text="No records available for graph",
            fg="red"
        )

        return

    record_ids = [record[0] for record in records]

    bmi_values = [record[1] for record in records]

    plt.figure(figsize=(7, 4))

    plt.plot(
        record_ids,
        bmi_values,
        marker="o"
    )

    plt.title("BMI Trend")

    plt.xlabel("Record Number")

    plt.ylabel("BMI")

    plt.grid(True)

    plt.show()


# ---------------- MAIN WINDOW ----------------

root = tk.Tk()

root.title("BMI Calculator")

root.geometry("450x650")

root.resizable(False, False)


# ---------------- TITLE ----------------

title_label = tk.Label(
    root,
    text="BMI Calculator",
    font=("Arial", 20, "bold")
)

title_label.pack(pady=20)


# ---------------- NAME ----------------

name_label = tk.Label(
    root,
    text="Name",
    font=("Arial", 12)
)

name_label.pack()

name_entry = tk.Entry(
    root,
    width=30
)

name_entry.pack(pady=5)


# ---------------- WEIGHT ----------------

weight_label = tk.Label(
    root,
    text="Weight (kg)",
    font=("Arial", 12)
)

weight_label.pack()

weight_entry = tk.Entry(
    root,
    width=30
)

weight_entry.pack(pady=5)


# ---------------- HEIGHT ----------------

height_label = tk.Label(
    root,
    text="Height (m)",
    font=("Arial", 12)
)

height_label.pack()

height_entry = tk.Entry(
    root,
    width=30
)

height_entry.pack(pady=5)


# ---------------- CALCULATE BUTTON ----------------

calculate_button = tk.Button(
    root,
    text="Calculate BMI",
    width=20,
    command=calculate_bmi
)

calculate_button.pack(pady=15)


# ---------------- HISTORY BUTTON ----------------

history_button = tk.Button(
    root,
    text="View History",
    width=20,
    command=view_history
)

history_button.pack(pady=5)


# ---------------- GRAPH BUTTON ----------------

graph_button = tk.Button(
    root,
    text="Show BMI Trend",
    width=20,
    command=show_bmi_graph
)

graph_button.pack(pady=5)


# ---------------- RESULT ----------------

result_label = tk.Label(
    root,
    text="",
    font=("Arial", 14, "bold")
)

result_label.pack(pady=20)

# ---------------- BMI CATEGORY GUIDE ----------------

guide_label = tk.Label(
    root,
    text="BMI Category Guide",
    font=("Arial", 13, "bold")
)

guide_label.pack(pady=5)


underweight_label = tk.Label(
    root,
    text="Below 18.5  -  Underweight",
    font=("Arial", 10)
)

underweight_label.pack()


normal_label = tk.Label(
    root,
    text="18.5 - 24.9  -  Normal",
    font=("Arial", 10)
)

normal_label.pack()


overweight_label = tk.Label(
    root,
    text="25.0 - 29.9  -  Overweight",
    font=("Arial", 10)
)

overweight_label.pack()


obese_label = tk.Label(
    root,
    text="30.0 or above  -  Obese",
    font=("Arial", 10)
)

obese_label.pack()


# ---------------- START APP ----------------

root.mainloop()