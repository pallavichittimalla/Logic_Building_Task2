# Problem 10: Average Marks

def calculate_average(marks):
    average = sum(marks) / len(marks)
    print("Average Marks:", average)

if __name__ == "__main__":
    marks = [60, 75, 80, 70, 77]
    calculate_average(marks)
