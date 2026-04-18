import matplotlib.pyplot as plt


x = [1, 2, 3, 4]
y = [10, 20, 25, 30]
plt.plot(x, y)
plt.show()


x = ["A", "B", "C"]
y = [10, 20, 15]
plt.bar(x, y)
plt.show()


labels = ["A", "B", "C"]
sizes = [30, 40, 30]
plt.pie(sizes, labels=labels)
plt.show()


x = [1, 2, 3, 4]
y = [10, 15, 13, 20]
plt.scatter(x, y)
plt.show()


x = [1, 2, 3]
y = [4, 5, 6]
plt.plot(x, y)
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.title("Sample Graph")
plt.show()


x = [1, 2, 3]
plt.plot(x, [1, 2, 3])
plt.plot(x, [3, 2, 1])
plt.show()