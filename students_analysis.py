import pandas as pd

df = pd.read_csv("student.csv")

# Basic statistics
print("Mean score:", df["score"].mean())
print("Median score:", df["score"].median())

# Average score per city
print("\nAverage score per city:")
print(df.groupby("city")["score"].mean())

# Show students who scored 80 or higher
print("\nStudents scoring 80+:")
print(df[df["score"] >= 80])

# Correlation between study hours and score
print("\nCorrelation:")
print(df["hours"].corr(df["score"]))