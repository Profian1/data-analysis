# data_analysis.py
# This script performs data analysis and visualization on the Iris dataset.
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris

# 1. Data Loading and Initial Inspection
# Load the Iris dataset from sklearn
iris = load_iris()

# Create a Pandas DataFrame
df = pd.DataFrame(iris.data, columns=iris.feature_names)
df['species'] = iris.target
df['species'] = df['species'].map({0: 'setosa', 1: 'versicolor', 2: 'virginica'})

print("✅ Dataset successfully loaded!\n")

# Display first few rows
print("First 5 rows of the dataset:")
display(df.head())

# Check data types and missing values
print("\nDataset Info:")
print(df.info())

print("\nMissing Values in Each Column:")
print(df.isnull().sum())

# (No missing data in this dataset, but we show how to handle it)
df = df.dropna()

# Summary statistics
# Statistical summary
print("\nStatistical Summary:")
display(df.describe())

# Group by species and compute mean values
group_means = df.groupby('species').mean()
print("\nAverage Measurements per Species:")
display(group_means)

# Observations
print("\nObservations:")
print("- Virginica flowers tend to have the largest petals and sepals.")
print("- Setosa flowers generally have the smallest features.")
print("- There are clear numerical differences among the species, making classification possible.")

# Visualizations
# Set Seaborn style for better visuals
sns.set(style="whitegrid", palette="muted")

# 1️⃣ Line Chart: Example (mean petal length per species)
plt.figure(figsize=(7,4))
plt.plot(group_means.index, group_means["petal length (cm)"], marker='o')
plt.title("Average Petal Length per Species")
plt.xlabel("Species")
plt.ylabel("Petal Length (cm)")
plt.show()

# 2️⃣ Bar Chart: Compare average sepal width per species
plt.figure(figsize=(7,4))
sns.barplot(x='species', y='sepal width (cm)', data=df, ci=None)
plt.title("Average Sepal Width by Species")
plt.xlabel("Species")
plt.ylabel("Sepal Width (cm)")
plt.show()

# 3️⃣ Histogram: Distribution of petal length
plt.figure(figsize=(7,4))
plt.hist(df["petal length (cm)"], bins=20, color='teal', edgecolor='black')
plt.title("Distribution of Petal Length")
plt.xlabel("Petal Length (cm)")
plt.ylabel("Frequency")
plt.show()

# 4️⃣ Scatter Plot: Sepal length vs. petal length
plt.figure(figsize=(7,4))
sns.scatterplot(x='sepal length (cm)', y='petal length (cm)', hue='species', data=df, s=80)
plt.title("Sepal Length vs. Petal Length by Species")
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Petal Length (cm)")
plt.legend(title='Species')
plt.show()
