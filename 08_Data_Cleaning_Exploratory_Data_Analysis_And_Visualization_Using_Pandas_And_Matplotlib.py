import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("./data/experiment_8_student_perfomance.csv")

print("--- Original Dataset ---")
print(df.head())

print("\nDataset Shape: ", df.shape)

print("\n--- Missing Values ---")
print(df.isnull().sum())
print("\nDuplicates Records: ", df.duplicated().sum())

num_cols = df.select_dtypes(include=np.number).columns

for col in num_cols:
    df[col] = df[col].fillna[df[col].median()]

# handle missing categorical values
cat_cols = df.select_dtypes(includes="object").columns

for col in cat_cols:
    df[col] = df[col].fillna(df[col].mode()[0])

# Remove duplicates records
df.drop_duplicates(inplace=True)

# Calculate average score
df["Average_Score"] = df[
    ["Assignment_Score", "Exam_Score"]
].mean(axis=1)

df["Perfomance"] = pd.cut(
    df["Average_Score"],
    bins = [-1, 50, 70, 85, 100],
    labels=[
        "Needs Improvement",
        "Average",
        "Good",
        "Excellent"
    ])

print("\n--- CLEANED DATASET ---")
print(df.head(10))

print("\nCleaned Dataset Shape:", df.shape)

#Statistical analysis
print("\nCleaned Dataset Shape:", df.shape)

# Statistical analysis
print("\n---- STATISTICAL SUMMARY ----")
print(df.desribe().round(2))

# Department wise analysis
dept_analysis = df.groupby(
    "Department"
) ["Exam_Score"].mean()


