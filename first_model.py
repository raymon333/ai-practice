import pandas as pd 
import numpy as np 

df = pd.read_csv("student.csv")
X = df["hours"]
y = df["score"]
slope, intercept = np.polyfit(X, y, 1)

print("Slope:", slope)
print("Intercept:", intercept)

# Prediction function
def predict(hours):
    return slope * hours + intercept
