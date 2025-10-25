import pandas as pd
import os

# Paths
raw_data_path = "data/raw/local_business_data.csv"
processed_path = "data/processed/"

# Load the raw dataset
df = pd.read_csv(raw_data_path)
print("✅ Raw data loaded successfully")

# Step 1: View first few rows
print("\n🔹 First 5 rows of data:")
print(df.head())

# Step 2: Check for missing values
print("\n🔹 Checking for missing values:")
print(df.isnull().sum())

# Step 3: Drop duplicate rows (if any)
df = df.drop_duplicates()

# Step 4: Clean column names (remove spaces)
df.columns = [col.strip().replace(" ", "_") for col in df.columns]

# Step 5: Handle missing values if any (fill with 0 or mean)
df = df.fillna(0)

# Step 6: Convert data types (if needed)
df["Year"] = df["Year"].astype(int)
df["Revenue_(in_₹)"] = df["Revenue_(in_₹)"].astype(float)
df["Growth_Rate_(%)"] = df["Growth_Rate_(%)"].astype(float)

# Step 7: Save cleaned data
os.makedirs(processed_path, exist_ok=True)
output_file = os.path.join(processed_path, "cleaned_business_data.csv")
df.to_csv(output_file, index=False)

print(f"\n✅ Cleaned data saved to {output_file}")
