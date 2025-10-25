import pandas as pd
import random
import os

# Folder to save data
os.makedirs("data/raw", exist_ok=True)

# Sample data
business_names = ["GreenMart", "TechNova", "FoodHub", "StyleCorner", "EduSmart", "MediCare", "AgroWorld", "BuildX", "FinServe", "QuickFix"]
locations = ["Chennai", "Coimbatore", "Madurai", "Salem", "Tiruchirapalli", "Erode"]
categories = ["Retail", "Food", "Technology", "Education", "Healthcare", "Agriculture", "Construction", "Finance", "Services"]

data = []

for i in range(1, 51):  # 50 sample businesses
    business = {
        "Business_ID": f"BIZ{i:03}",
        "Business_Name": random.choice(business_names),
        "Location": random.choice(locations),
        "Category": random.choice(categories),
        "Revenue (in ₹)": random.randint(100000, 5000000),
        "Employees": random.randint(5, 500),
        "Growth_Rate (%)": round(random.uniform(0.5, 25.0), 2),
        "Year": random.choice([2019, 2020, 2021, 2022, 2023, 2024])
    }
    data.append(business)

# Convert to DataFrame
df = pd.DataFrame(data)

# Save to CSV
df.to_csv("data/raw/local_business_data.csv", index=False)
print("✅ Sample local business data generated and saved in data/raw/local_business_data.csv")
