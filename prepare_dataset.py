import pandas as pd

# Column names for the Cleveland dataset
columns = [
    'age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 
    'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal', 'target'
]

# Load the raw dataset
df = pd.read_csv('processed.cleveland.data', header=None, names=columns)

# Replace '?' with NaN (missing values)
df.replace('?', pd.NA, inplace=True)

# Drop rows with missing values
df.dropna(inplace=True)

# Convert all columns to numeric
df = df.apply(pd.to_numeric)

# Save as CSV
df.to_csv('heart.csv', index=False)

print("Dataset saved as heart.csv")
