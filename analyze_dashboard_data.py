import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings('ignore')

print("="*80)
print("TABLEAU DASHBOARD DATA ANALYSIS")
print("="*80)

# Load data
df = pd.read_excel('data/dashboard_sales_data.xlsx')

print("\n1. DATASET OVERVIEW")
print("-" * 80)
print(f"Shape: {df.shape}")
print(f"\nColumns ({len(df.columns)}):")
for i, col in enumerate(df.columns, 1):
    print(f"  {i}. {col}")

print("\n2. DATA TYPES")
print("-" * 80)
print(df.dtypes)

print("\n3. FIRST 10 ROWS")
print("-" * 80)
print(df.head(10))

print("\n4. DESCRIPTIVE STATISTICS")
print("-" * 80)
print(df.describe())

print("\n5. MISSING VALUES")
print("-" * 80)
missing = df.isnull().sum()
print(missing[missing > 0] if missing.sum() > 0 else "No missing values")

print("\n6. FIELD CATEGORIES")
print("-" * 80)

date_fields = [col for col in df.columns if 'date' in col.lower() or df[col].dtype == 'datetime64[ns]']
numeric_fields = df.select_dtypes(include=[np.number]).columns.tolist()
categorical_fields = df.select_dtypes(include=['object']).columns.tolist()

print(f"\nDate Fields ({len(date_fields)}):")
for col in date_fields:
    print(f"  - {col}")

print(f"\nNumeric Fields ({len(numeric_fields)}):")
for col in numeric_fields:
    print(f"  - {col}")

print(f"\nCategorical Fields ({len(categorical_fields)}):")
for col in categorical_fields:
    unique_count = df[col].nunique()
    print(f"  - {col}: {unique_count} unique values")
    if unique_count <= 10:
        print(f"    Values: {df[col].unique().tolist()}")

print("\n7. BUSINESS METRICS PREVIEW")
print("-" * 80)
if 'Sales' in df.columns and 'Profit' in df.columns:
    print(f"Total Sales: ${df['Sales'].sum():,.2f}")
    print(f"Total Profit: ${df['Profit'].sum():,.2f}")
    print(f"Overall Profit Margin: {(df['Profit'].sum() / df['Sales'].sum() * 100):.2f}%")
    print(f"Number of Orders: {df.shape[0]}")
    print(f"Average Order Value: ${df['Sales'].mean():,.2f}")

print("\n" + "="*80)
print("ANALYSIS COMPLETE")
print("="*80)
