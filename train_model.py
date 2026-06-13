import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
import pickle

# Load dataset
df = pd.read_csv("house_data.csv")

# Select features
X = df[['bedrooms', 'bathrooms', 'sqft_living']]
y = df['price']

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Evaluate
predictions = model.predict(X_test)
score = r2_score(y_test, predictions)

print(f"R2 Score: {score:.2f}")

# Save model
with open("house_price_model.pkl", "wb") as file:
    pickle.dump(model, file)

print("Model Saved Successfully!")