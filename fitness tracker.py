import tkinter as tk
from tkinter import messagebox

# ---------------- FITNESS LOGIC ---------------- #

def calculate_fitness():
    try:
        steps = int(steps_entry.get())
        calories = float(calories_entry.get())
        water = float(water_entry.get())
        workout = int(workout_entry.get())

        score = 0

        if steps >= 8000:
            score += 1
        if calories >= 300:
            score += 1
        if water >= 3:
            score += 1
        if workout >= 30:
            score += 1

        if score == 4:
            status = " Excellent! You're very fit."
        elif score == 3:
            status = " Good! Keep improving."
        elif score == 2:
            status = " Average. Needs consistency."
        else:
            status = " Poor. Start taking fitness seriously."

        result_label.config(text=status)

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numeric values.")

def reset_data():
    steps_entry.delete(0, tk.END)
    calories_entry.delete(0, tk.END)
    water_entry.delete(0, tk.END)
    workout_entry.delete(0, tk.END)
    result_label.config(text="")

# ---------------- GUI ---------------- #

root = tk.Tk()
root.title("Fitness Tracker")
root.geometry("400x450")
root.resizable(False, False)

title = tk.Label(root, text="🏋 Fitness Tracker", font=("Arial", 18, "bold"))
title.pack(pady=10)

frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="Steps Walked:").grid(row=0, column=0, pady=5, sticky="w")
steps_entry = tk.Entry(frame)
steps_entry.grid(row=0, column=1)

tk.Label(frame, text="Calories Burned:").grid(row=1, column=0, pady=5, sticky="w")
calories_entry = tk.Entry(frame)
calories_entry.grid(row=1, column=1)

tk.Label(frame, text="Water Intake (L):").grid(row=2, column=0, pady=5, sticky="w")
water_entry = tk.Entry(frame)
water_entry.grid(row=2, column=1)

tk.Label(frame, text="Workout Time (min):").grid(row=3, column=0, pady=5, sticky="w")
workout_entry = tk.Entry(frame)
workout_entry.grid(row=3, column=1)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=15)

tk.Button(btn_frame, text="Check Fitness", command=calculate_fitness, width=15).grid(row=0, column=0, padx=10)
tk.Button(btn_frame, text="Reset", command=reset_data, width=15).grid(row=0, column=1)

result_label = tk.Label(root, text="", font=("Arial", 12, "bold"), fg="green")
result_label.pack(pady=20)

root.mainloop()