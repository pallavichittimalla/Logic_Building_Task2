# Problem 9: Check if Key Exists

def check_key(dictionary, key):
    if key in dictionary:
        print("Employee exists")
    else:
        print("Employee does not exist")

if __name__ == "__main__":
    employees = {"Ravi": 75000, "Anita": 68000}
    check_key(employees, "Ravi")
