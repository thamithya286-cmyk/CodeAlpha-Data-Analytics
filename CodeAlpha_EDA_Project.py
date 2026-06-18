import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

import os
print(os.listdir())

df = pd.read_excel("Dataset.csv.xlsx")

print(df.head())
print(df.shape)
print(df.info())
print(df.describe())

print(df.isnull().sum())

df["Cuisines"].fillna("unknown", inplace=True)

df["City"].value_counts().head(10)

df["Cuisines"].value_counts().head(10)
df["Aggregate rating"].describe()
df["Rating text"].value_counts()

df["City"].value_counts().head(10).plot(kind="bar")
plt.title("Top 10 Cities with Most Restaurants")
plt.show()

df["Aggregate rating"].plot(kind="hist",bins=20)
plt.title("Rating Distribution")
plt.show()

df["Has Online delivery"].value_counts().plot(kind="pie",autopct="%1.1f%%")
plt.title("Price Range Distribution")
plt.show()

df.to_csv("cleaned_dataset.csv", index=False)