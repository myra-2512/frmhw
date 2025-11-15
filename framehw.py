
from tkinter import *
from tkinter import messagebox
import datetime
import calendar

root = Tk()
root.title("Age Calculator")
root.geometry("500x500")
root.resizable(False, False)

today = datetime.date.today()

# Current date inputs (pre-filled with today's date)
Label(root, text="Current Year:").pack(anchor="w", padx=10, pady=(10,0))
entry_cyear = Entry(root)
entry_cyear.insert(0, str(today.year))
entry_cyear.pack(fill="x", padx=10)

Label(root, text="Current Month:").pack(anchor="w", padx=10, pady=(8,0))
entry_cmonth = Entry(root)
entry_cmonth.insert(0, str(today.month))
entry_cmonth.pack(fill="x", padx=10)

Label(root, text="Current Day:").pack(anchor="w", padx=10, pady=(8,0))
entry_cday = Entry(root)
entry_cday.insert(0, str(today.day))
entry_cday.pack(fill="x", padx=10)

# Birth date inputs
Label(root, text="Birth Year:").pack(anchor="w", padx=10, pady=(8,0))
entry_byear = Entry(root)
entry_byear.pack(fill="x", padx=10)

Label(root, text="Birth Month:").pack(anchor="w", padx=10, pady=(8,0))
entry_bmonth = Entry(root)
entry_bmonth.pack(fill="x", padx=10)

Label(root, text="Birth Day:").pack(anchor="w", padx=10, pady=(8,0))
entry_bday = Entry(root)
entry_bday.pack(fill="x", padx=10)

result_label = Label(root, text="", font=("Arial", 12), fg="blue")
result_label.pack(pady=(10,0))

def calculate_age():
    try:
        cyear = int(entry_cyear.get().strip())
        cmonth = int(entry_cmonth.get().strip())
        cday = int(entry_cday.get().strip())
        byear = int(entry_byear.get().strip())
        bmonth = int(entry_bmonth.get().strip())
        bday = int(entry_bday.get().strip())
    except ValueError:
        messagebox.showerror("Invalid input", "Please enter valid integers for all fields.")
        return

    # validate dates
    try:
        current = datetime.date(cyear, cmonth, cday)
        birth = datetime.date(byear, bmonth, bday)
    except ValueError as e:
        messagebox.showerror("Invalid date", str(e))
        return

    if current < birth:
        messagebox.showerror("Invalid dates", "Current date must be the same or after the birth date.")
        return

    years = cyear - byear
    months = cmonth - bmonth
    days = cday - bday

    if days < 0:
        # borrow days from previous month
        prev_month = cmonth - 1
        prev_year = cyear
        if prev_month == 0:
            prev_month = 12
            prev_year -= 1
        days_in_prev_month = calendar.monthrange(prev_year, prev_month)[1]
        days += days_in_prev_month
        months -= 1

    if months < 0:
        months += 12
        years -= 1

    result_label.config(text=f"Age: {years} years, {months} months, {days} days")

btn_calculate = Button(root, text="Calculate Age", command=calculate_age)
btn_calculate.pack(pady=8)

root.mainloop()
# ...existing code...