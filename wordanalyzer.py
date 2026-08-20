''' The program that takes a short message or sentance from the user and perform some action '''

msg = input("Enter your message: ")

msg = " ".join(msg.lower().split())

words = msg.split()

total_words = len(words)
unique_words = set(words)
repeated_words = [word for word in unique_words if words.count(word) > 1]

print("Message:", msg)
print("Total words:", total_words)
print("Unique words:", len(unique_words))
print("Repeated words:", len(repeated_words))

check = input("Enter a word to search: ").lower()

if check in words:
    print("Word is Present")
else:
    print("Word is not Present")