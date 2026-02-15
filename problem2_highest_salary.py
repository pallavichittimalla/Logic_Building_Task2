# Problem 2: Highest Salary

def highest_salary(employees):
    highest_employee = max(employees, key=employees.get)
    print("Highest Salary:", highest_employee, "-", employees[highest_employee])

if __name__ == "__main__":
    employees = {
        "Ravi": 75000,
        "Anita": 68000,
        "Kiran": 72000
    }
    highest_salary(employees)
