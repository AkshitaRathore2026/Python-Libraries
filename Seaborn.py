import seaborn as sns
import matplotlib.pyplot as plt


# sns.set_style("darkgrid")
sns.set_style("whitegrid")
sns.set_style("dark")
# sns.set_style("ticks")


x = ["A", "B", "C"]
y = [10, 20, 15]
sns.barplot(x=x, y=y)
plt.show()


sns.lineplot(x=[1,2,3], y=[4,5,6])
plt.show()


data = [10, 20, 20, 30, 40]
sns.histplot(data)
plt.show()


sns.scatterplot(x=[1,2,3], y=[4,5,6])
plt.show()


import numpy as np
data = np.array([[1, 2], [3, 4]])
sns.heatmap(data, annot=True)
plt.show()
