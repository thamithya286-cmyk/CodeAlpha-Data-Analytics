import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel("Dataset.csv.xlsx")

plt.figure(figsize=(10,5))

df["City"].value_counts().head(10).plot(kind="bar")

plt.title("Top 10 Cities with Most Restaurants")
plt.xlabel("City")
plt.ylabel("Number of Restaurants")
plt.tight_layout()
plt.show()

plt.figure(figsize=(8,5))

df["Aggregate rating"].plot(kind="hist",bins=20)

plt.title("Restaurants Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()