# netflix_cleaning.py
# ------------------------------------------
# Netflix Titles Data Cleaning Project
# Author: Krishna Chaitanya Durgi
# ------------------------------------------

import pandas as pd

# Load the dataset
df = pd.read_excel("netflix_titles.xlsx")

# 1. Inspect dataset
print("Initial shape:", df.shape)
print("Missing values before cleaning:", df.isnull().sum().sum())

# 2. Fill missing values with 'Unknown'
df.fillna("Unknown", inplace=True)

# 3. Remove duplicate rows
df.drop_duplicates(inplace=True)

# 4. Clean and standardize column names
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# 5. Convert 'date_added' to datetime format
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')

# 6. Trim extra spaces and standardize text formats
text_cols = df.select_dtypes(include=['object']).columns
for col in text_cols:
    df[col] = df[col].astype(str).str.strip().str.title()

# 7. Verify data types
print("\nData types after cleaning:\n", df.dtypes)

# 8. Final shape and missing values check
print("\nFinal shape:", df.shape)
print("Missing values after cleaning:", df.isnull().sum().sum())

# 9. Save the cleaned dataset
df.to_excel("netflix_titles_cleaned.xlsx", index=False)
print("\n✅ Cleaning complete! File saved as 'netflix_titles_cleaned.xlsx'")
