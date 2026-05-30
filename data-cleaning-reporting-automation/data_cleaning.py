import pandas as pd

# Load dataset
df = pd.read_csv("sample_data.csv")

# Remove duplicates
df = df.drop_duplicates()

# Fill missing values
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Salary"] = df["Salary"].fillna(df["Salary"].mean())

# Save cleaned data
df.to_csv("cleaned_data.csv", index=False)

# Generate report
print("Total Records:", len(df))
print("\nSummary:")
print(df.describe())

print("\nData cleaning completed successfully!")