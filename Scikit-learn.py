import sklearn


from sklearn.linear_model import LinearRegression
import numpy as np
# data
X = np.array([[1], [2], [3], [4]])
y = np.array([2, 4, 6, 8])
# model
model = LinearRegression()
model.fit(X, y)
# prediction
print(model.predict([[5]]))  # Output: ~10


from sklearn.tree import DecisionTreeClassifier
X = [[0], [1]]
y = [0, 1]
model = DecisionTreeClassifier()
model.fit(X, y)
print(model.predict([[1]]))


from sklearn.model_selection import train_test_split
X = [[1], [2], [3], [4]]
y = [2, 4, 6, 8]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)


from sklearn.metrics import accuracy_score
y_true = [0, 1]
y_pred = [0, 1]
print(accuracy_score(y_true, y_pred))