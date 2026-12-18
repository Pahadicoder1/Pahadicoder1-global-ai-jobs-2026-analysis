import pandas as pd

# Load dataset
df = pd.read_csv(
    r"C:\Users\admin\OneDrive\Desktop\global_ai_jobs_2026.csv"
)

# Dataset overview
print(df.head())

print(df.describe())

print(df.dtypes)

# Check duplicate rows
print("Duplicate Rows:", df.duplicated().sum())


# Rename columns
df.rename(columns={
    "Remote_Work_%": "Remote Work Percentage",
    "Bonus_%": "Bonus Percentage",
    "Automation_Risk_%": "Automation Risk Percentage",
    "Job_Growth_Projection_%": "Job Growth Projection Percentage"
}, inplace=True)


# Check updated columns
print(df.columns)


# Check missing values
print(df.isnull().sum())


# Handle missing values
print(df["Required_Certifications"].unique())

df["Required_Certifications"] = df["Required_Certifications"].fillna(
    "No Certification Required"
)


# Verify missing values after cleaning
print(df.isnull().sum())

print(df["Required_Certifications"].unique())


# Final dataset information
df.info()


# Save cleaned dataset
df.to_csv(
    r"C:\Users\admin\OneDrive\Desktop\global_ai_jobs_2026_cleaned.csv",
    index=False
)

print("Dataset cleaned and saved successfully!")














