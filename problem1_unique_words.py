# Problem 1: Unique Words in a Sentence

def unique_words(sentence):
    words = sentence.split()
    unique = set(words)
    print("Unique words count:", len(unique))
    print("Unique words:", unique)

if __name__ == "__main__":
    sentence = "python is easy and python is powerful"
    unique_words(sentence)
