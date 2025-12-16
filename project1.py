import tkinter as tk
from tkinter import messagebox
import datetime
import pyttsx3

# ---------------------- Functions ----------------------

def day_of_the_week():
    date_str = entry_input.get()
    format = "%d-%m-%Y"
    try:
        date_obj = datetime.datetime.strptime(date_str, format)
        day_name = date_obj.strftime("%A")
        messagebox.showinfo("Day of the Week", f"On {date_str}, the day is {day_name}.")
    except ValueError:
        messagebox.showerror("Error", "Invalid date format! Use DD-MM-YYYY.")


def age_calculator():
    date_str = entry_input.get()
    format = "%d-%m-%Y"
    try:
        birth_date = datetime.datetime.strptime(date_str, format).date()
    except ValueError:
        messagebox.showerror("Error", "Invalid date! Use DD-MM-YYYY.")
        return

    today = datetime.date.today()
    initial_age = today.year - birth_date.year

    try:
        current_year_birthday = datetime.date(today.year, birth_date.month, birth_date.day)
    except ValueError:
        current_year_birthday = datetime.date(today.year, 2, 28)

    if today < current_year_birthday:
        final_age = initial_age - 1
    else:
        final_age = initial_age

    messagebox.showinfo("Age Calculator", f"You are {final_age} years old.")


def countdown():
    date_str = entry_input.get()
    format = "%d-%m-%Y %H:%M:%S"

    try:
        future = datetime.datetime.strptime(date_str, format)
    except ValueError:
        messagebox.showerror("Error", "Use format DD-MM-YYYY HH:MM:SS")
        return

    def update_countdown():
        now = datetime.datetime.now()
        remaining = future - now

        if remaining.total_seconds() <= 0:
            lbl_output.config(text="⏰ Time's up!")
            pyttsx3.speak("The countdown is over.")
            return

        total = int(remaining.total_seconds())
        days = total // 86400
        hours = (total // 3600) % 24
        minutes = (total // 60) % 60
        seconds = total % 60

        lbl_output.config(text=f"Time Left: {days}d {hours}h {minutes}m {seconds}s")
        window.after(1000, update_countdown)

    update_countdown()

# ---------------------- GUI Setup ----------------------

window = tk.Tk()
window.title("Date & Time Utility App")
window.geometry("500x400")
window.config(bg="#F5F5DC")

lbl_title = tk.Label(window, text="Date Time Application", font=("Arial", 20, "bold"), bg="#F5F5DC", fg="black")
lbl_title.pack(pady=20)

entry_input = tk.Entry(window, font=("Arial", 14), width=30)
entry_input.pack(pady=10)

frame_buttons = tk.Frame(window, bg="#F5F5DC")
frame_buttons.pack(pady=20)

btn_day = tk.Button(frame_buttons, text="Day of Week", font=("Arial", 12), width=15, command=day_of_the_week)
btn_day.grid(row=0, column=0, padx=10, pady=5)

btn_age = tk.Button(frame_buttons, text="Age Calculator", font=("Arial", 12), width=15, command=age_calculator)
btn_age.grid(row=1, column=0, padx=10, pady=5)

btn_countdown = tk.Button(frame_buttons, text="Countdown", font=("Arial", 12), width=15, command=countdown)
btn_countdown.grid(row=2, column=0, padx=10, pady=5)

lbl_output = tk.Label(window, text="", font=("Arial", 14), bg="#F5F5DC", fg="black")
lbl_output.pack(pady=20)

window.mainloop()

