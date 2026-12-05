
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

# Generate student data
np.random.seed(42)

hours = np.random.uniform(0, 10, 100)

# Change noise from 6 to 30 for Experiment 1
noise_level = 6
noise = np.random.normal(0, noise_level, 100)

scores = 45 + 5 * hours + noise

X = hours.reshape(-1, 1)
y = scores

# Split the dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Predictions
predictions = model.predict(X_test)

# Evaluation
mae = mean_absolute_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

print("Slope:", model.coef_[0])
print("Intercept:", model.intercept_)
print("MAE:", mae)
print("R2:", r2)
