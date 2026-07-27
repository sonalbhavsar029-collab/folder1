import pandas as pd
import numpy as np


# --------------------------
# Load Dataset
# --------------------------
data = pd.read_csv(r"C:\Users\Acer\Documents\masai class project\folder 1\matches.csv")


# Load datasets
# --------------------------
# Task 1
# --------------------------

print("="*50)
print("Dataset Shape")
print("="*50)
print(data.shape)

print("\n")

print("="*50)
print("Dataset Information")
print("="*50)
print(data.info())

print("\n")

print("="*50)
print("Statistical Summary")
print("="*50)
print(data.describe(include='all'))
# --------------------------
# Missing Values
# --------------------------

print("\n")

print("="*50)
print("Missing Values")
print("="*50)

missing = data.isnull().sum()

missing = missing[missing > 0]

if len(missing) == 0:
    print("No missing values found.")
else:
    print(missing)

# --------------------------
# Check Data Types
# --------------------------

print("\n")

print("="*50)
print("Column Data Types")
print("="*50)

print(data.dtypes)

# ====================================================
# Convert Object Columns to Numeric if Possible
# ====================================================

for column in data.columns:

    if data[column].dtype == "object":

        try:
            cleaned = (
                data[column]
                .astype(str)
                .str.replace(",", "", regex=False)
                .str.replace("$", "", regex=False)
                .str.replace("%", "", regex=False)
            )

            converted = pd.to_numeric(cleaned)

            data[column] = converted

            print(f"{column} converted to numeric")

        except:
            pass

# task 2
# -----------------------------
# 1. Handle Missing Values
# -----------------------------


print(data.isnull().sum())

for col in data.columns:
    if data[col].isnull().sum() > 0:

        # If missing values > 10% drop column
        if data[col].isnull().sum() > len(data)*0.10:
            data = data.drop(columns=[col])
            print(col, "column dropped")

        # Fill numeric values with median
        elif data[col].dtype in ['int64','float64']:
         data[col] = data[col].fillna(data[col].median())
        print(col, "filled with median")

        # Fill categorical values with mode
    else:
        data[col] = data[col].fillna(data[col].mode()[0])
        print(col, "filled with mode")



# -----------------------------
# 2. Correct Data Types
# -----------------------------

for col in data.columns:
    if data[col].dtype == 'object':

        data[col] = data[col].str.replace(",", "")
        data[col] = data[col].str.replace("₹", "")
        data[col] = data[col].str.replace("$", "")

        try:
            data[col] = data[col].astype(float)
            print(col, "converted to numeric")
        except:
            pass


# -----------------------------
# 3. Remove Duplicate Rows
# -----------------------------

print("Duplicate Rows:", data.duplicated().sum())

data.drop_duplicates(inplace=True)


# -----------------------------
# 4. Outlier Detection (IQR)
# -----------------------------

numeric_cols = data.select_dtypes(include='number').columns

for col in numeric_cols[:2]:   # first two numeric columns

    Q1 = data[col].quantile(0.25)
    Q3 = data[col].quantile(0.75)

    IQR = Q3 - Q1

    lower = Q1 - 1.5*IQR
    upper = Q3 + 1.5*IQR

    print(col, "Outliers:",
          ((data[col] < lower) | (data[col] > upper)).sum())

    # Cap outliers
    data[col] = np.where(data[col] < lower, lower, data[col])
    data[col] = np.where(data[col] > upper, upper, data[col])


# Save cleaned file
data.to_csv("cleaned_dataset_matches.csv", index=False)

print("Cleaning Completed")
print(data.shape)
