def count_words(filename):
    word_counts = {}

    with open(filename, "r",) as file:
        
        for line in file:
            # Normalize: lowercase and split into words
            words = line.lower().split()

            for word in words:
                # Optionally strip punctuation
                word = "".join(char for char in word if char.isalnum())

                if word:  # avoid empty strings
                    word_counts[word] = word_counts.get(word, 0) + 1

    return word_counts

# Test the function
counts = count_words("examplecount.txt")
print(counts)
