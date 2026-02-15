# Problem 5: Attendance Percentage

def attendance_percentage(attendance):
    present = attendance.count("P")
    percentage = (present / len(attendance)) * 100
    print("Attendance Percentage:", percentage)

if __name__ == "__main__":
    attendance = ["P", "P", "A", "P", "P"]
    attendance_percentage(attendance)
