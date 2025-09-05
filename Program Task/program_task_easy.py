# Ask the user to enter a paragraph.
paragraph = input("Enter a paragraph: ")

# Convert the paragraph to lowercase and split it into individual words.
words = paragraph.lower().split()

# Create a dictionary to count how often each word appears.
word_count = {}

# Count the frequency of each word.
for word in words:
    if word in word_count:
        word_count[word] += 1  # If the word already exists, add 1 to its count.
    else:
        word_count[word] = 1   # If it's a new word, start its count at 1.

# Show the top 3 most frequent words.
print("Top 3 most frequent words:")
for _ in range(3):
    most_common_word = ""
    highest_count = 0

    # Find the word with the highest count.
    for current_word in word_count:
        if word_count[current_word] > highest_count:
            most_common_word = current_word
            highest_count = word_count[current_word]

    print(f" '{most_common_word}' : appears {highest_count} time[s]")
    del word_count[most_common_word]  # Remove the word so it's not counted again.