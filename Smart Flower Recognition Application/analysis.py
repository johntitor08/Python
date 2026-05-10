# analysis.py
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()
df = pd.DataFrame(data=iris.data, columns=iris.feature_names)
df["species"] = iris.target

# Türleri isimlendirme
df["species"] = df["species"].map({0: "setosa", 1: "versicolor", 2: "virginica"})

# Scatter plot
sns.pairplot(df, hue="species")
plt.savefig("static/iris_pairplot.png")
print("✅ Grafik kaydedildi: static/iris_pairplot.png")
