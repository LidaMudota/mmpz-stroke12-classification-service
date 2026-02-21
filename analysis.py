import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/healthcare-dataset-stroke-data.csv")

print(df.head())

df["stroke"].hist()
plt.title("Stroke distribution")
plt.xlabel("Stroke")
plt.ylabel("Count")
plt.show()