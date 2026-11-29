
import numpy as np

# Calculate cosine similarity
def cosine_similarity(a, b):
    a = np.array(a)
    b = np.array(b)

    return np.dot(a, b) / (
        np.linalg.norm(a) * np.linalg.norm(b)
    )


# PART 1: Test three vector pairs

pairs = [
    ([1, 0], [1, 0]),
    ([1, 0], [0, 1]),
    ([1, 2, 3], [2, 4, 6])
]

for a, b in pairs:
    score = cosine_similarity(a, b)
    print(f"{a} and {b} -> {score:.4f}")


# PART 2: Movie recommendation engine

movies = {
    "Action Hero": [9, 2, 1],
    "Comedy Night": [2, 9, 2],
    "Love Story": [1, 2, 9]
}

# User taste: action, comedy, romance
user_taste = [8, 2, 1]

scores = {}

for movie, features in movies.items():
    score = cosine_similarity(user_taste, features)
    scores[movie] = score

    print(f"{movie}: {score:.4f}")


# Find the most similar movie
best_movie = max(scores, key=scores.get)

print("\nRecommended movie:", best_movie)
print("Similarity:", round(scores[best_movie], 4))
