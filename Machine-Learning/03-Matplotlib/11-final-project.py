import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("C:\\00-system A\\Study\\Computer_science\\Machine-Learning\\03-Matplotlib\\12-pokemon-data.csv", index_col = "Name")


type_values = df["Type1"].value_counts(ascending=True)

plt.barh(type_values.index, type_values.values,
         color="lightgreen",
         edgecolor="Black")

plt.title("Pokemon Type Distribution")
plt.xlabel("Number of Pokemon")
plt.ylabel("Type")
plt.tight_layout()
plt.show()
