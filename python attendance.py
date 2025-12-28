import csv
from datetime import date
import os

today = date.today()

# ---------- Read student names ----------
students = []
with open("students.csv", "r") as f:
    reader = csv.reader(f)
    for row in reader:
        students.append(row[0])

file_exists = os.path.exists("attendance.csv")

# ---------- Read last date ----------
last_date = None
if file_exists:
    with open("attendance.csv", "r") as f:
        reader = csv.reader(f)
        rows = list(reader)
        if len(rows) > 1:
            last_date = rows[-1][1]

# ---------- Open attendance file ----------
file = open("attendance.csv", "a", newline="")
writer = csv.writer(file)

# ---------- Header ----------
if not file_exists:
    writer.writerow(["Name", "Date", "Status"])

# ---------- Date gap ----------
if last_date and str(today) != last_date:
    writer.writerow([])   # blank row

print("\nMark Attendance")
print("P = Present | A = Absent\n")

present_count = 0
absent_count = 0

# ---------- Mark attendance ----------
for student in students:
    status = input(f"{student} (P/A): ")

    if status.lower() == "p":
        status = "Present"
        present_count += 1
    else:
        status = "Absent"
        absent_count += 1

    writer.writerow([student, today, status])

# ---------- Write totals ----------
writer.writerow([])
writer.writerow(["Total Present", present_count])
writer.writerow(["Total Absent", absent_count])

file.close()

print("\nAttendance Saved Successfully ✅")
print("Total Present:", present_count)
print("Total Absent:", absent_count)
