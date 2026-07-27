import pandas as pd
import numpy as np


# --------------------------
# Load Dataset
# --------------------------
df = pd.read_csv(r"C:\Users\Acer\Documents\masai class project\folder 1\deliveries.csv")


# Load datasets
# --------------------------
# Task 1
# --------------------------

print("="*50)
print("Dataset Shape")
print("="*50)
print(df.shape)

print("\n")

print("="*50)
print("Dataset Information")
print("="*50)
print(df.info())

print("\n")

print("="*50)
print("Statistical Summary")
print("="*50)
print(df.describe(include='all'))
# --------------------------
# Missing Values
# --------------------------

print("\n")

print("="*50)
print("Missing Values")
print("="*50)

missing = df.isnull().sum()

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

print(df.dtypes)

# ====================================================
# Convert Object Columns to Numeric if Possible
# ====================================================

for column in df.columns:

    if df[column].dtype == "object":

        try:
            cleaned = (
                df[column]
                .astype(str)
                .str.replace(",", "", regex=False)
                .str.replace("$", "", regex=False)
                .str.replace("%", "", regex=False)
            )

            converted = pd.to_numeric(cleaned)

            df[column] = converted

            print(f"{column} converted to numeric")

        except:
            pass

# task 2
# -----------------------------
# 1. Handle Missing Values
# -----------------------------


print(df.isnull().sum())

for col in df.columns:
    if df[col].isnull().sum() > 0:

        # If missing values > 10% drop column
        if df[col].isnull().sum() > len(df)*0.10:
            df.drop(col, axis=1, inplace=True)
            print(col, "column dropped")

        # Fill numeric values with median
        elif df[col].dtype in ['int64','float64']:
            df[col].fillna(df[col].median(), inplace=True)
            print(col, "filled with median")

        # Fill categorical values with mode
        else:
            df[col].fillna(df[col].mode()[0], inplace=True)
            print(col, "filled with mode")



# -----------------------------
# 2. Correct Data Types
# -----------------------------

for col in df.columns:
    if df[col].dtype == 'object':

        df[col] = df[col].str.replace(",", "")
        df[col] = df[col].str.replace("₹", "")
        df[col] = df[col].str.replace("$", "")

        try:
            df[col] = df[col].astype(float)
            print(col, "converted to numeric")
        except:
            pass


# -----------------------------
# 3. Remove Duplicate Rows
# -----------------------------

print("Duplicate Rows:", df.duplicated().sum())

df.drop_duplicates(inplace=True)


# -----------------------------
# 4. Outlier Detection (IQR)
# -----------------------------

numeric_cols = df.select_dtypes(include='number').columns

for col in numeric_cols[:2]:   # first two numeric columns

    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)

    IQR = Q3 - Q1

    lower = Q1 - 1.5*IQR
    upper = Q3 + 1.5*IQR

    print(col, "Outliers:",
          ((df[col] < lower) | (df[col] > upper)).sum())

    # Cap outliers
    df[col] = np.where(df[col] < lower, lower, df[col])
    df[col] = np.where(df[col] > upper, upper, df[col])


# Save cleaned file
df.to_csv("cleaned_dataset.csv", index=False)

print("Cleaning Completed")
print(df.shape)
