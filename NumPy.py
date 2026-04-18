import numpy as np


import numpy as np
arr1 = np.array([1, 2, 3, 4])
arr2 = np.array([[1,2],[3,4]])
print(arr1)
print(arr2)


arr = np.array([[1, 2], [3, 4]])
print(arr.ndim)   # dimensions
print(arr.shape)  # rows & columns
print(arr.size)   # total elements


arr = np.array([1, 2, 3])
print(arr + 2)   # [3 4 5]
print(arr * 2)   # [2 4 6]


arr = np.array([1, 2, 3, 4])
print(np.mean(arr))  # average
print(np.max(arr))   # max
print(np.min(arr))   # min
print(np.sum(arr))   # sum


print(np.zeros((2, 2)))   # all zeros
print(np.ones((2, 2)))    # all ones
print(np.arange(1, 10))   # range
print(np.linspace(0, 1, 5))  # equally spaced


arr = np.array([10, 20, 30, 40, 50])
print(arr[0])     # 10
print(arr[2:4])   # [30 40]


arr = np.array([1, 2, 3, 4])
new_arr = arr.reshape(2, 2)
print(new_arr)