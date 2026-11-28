
import json
import string

def count_words(text):
    text = text.lower()

    # Remove punctuation
    text = text.translate(
        str.maketrans("", "", string.punctuation)
    )

    words = text.split()
    counts = {}

    for word in words:
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1

    return counts


def most_common(counts):
    if not counts:
        return None

    return max(counts, key=counts.get)


# Read notes.txt
with open("notes.txt", "r") as file:
    text = file.read()

counts = count_words(text)
top_word = most_common(counts)

print("Word counts:", counts)
print("Top word:", top_word)

# Save results
with open("counts.json", "w") as file:
    json.dump(counts, file, indent=4)

