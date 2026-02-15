# Problem 7: Character Frequency

def char_frequency(text):
    frequency = {}
    for char in text:
        if char in frequency:
            frequency[char] += 1
        else:
            frequency[char] = 1
    print(frequency)

if __name__ == "__main__":
    text = "python"
    char_frequency(text)
