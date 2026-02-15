# Problem 6: Remove Duplicate Phone Numbers

def remove_duplicates(numbers):
    unique_numbers = set(numbers)
    print("Unique phone numbers:", unique_numbers)

if __name__ == "__main__":
    phone_numbers = [9876543210, 9123456789, 9876543210]
    remove_duplicates(phone_numbers)
