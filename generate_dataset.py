import pandas as pd
import numpy as np

np.random.seed(42)

n = 1000

bedrooms = np.random.randint(1, 7, n)
bathrooms = np.random.randint(1, 5, n)
sqft_living = np.random.randint(600, 5000, n)

price = (
    bedrooms * 50000
    + bathrooms * 30000
    + sqft_living * 120
    + np.random.randint(-50000, 50000, n)
)

df = pd.DataFrame({
    "bedrooms": bedrooms,
    "bathrooms": bathrooms,
    "sqft_living": sqft_living,
    "price": price
})

df.to_csv("house_data.csv", index=False)

print("Dataset created successfully!")