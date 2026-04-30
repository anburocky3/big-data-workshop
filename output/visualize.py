import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data.csv")

plt.bar(df["name"], df["marks"])
plt.title("Student Marks Distribution")
plt.xlabel("Name")
plt.ylabel("Marks")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()