import numpy as np
import scipy


from scipy import stats
data = [10, 20, 20, 30]
print(np.mean(data))   # mean
print(stats.mode(data))   # most frequent value


from scipy import integrate
result = integrate.quad(lambda x: x**2, 0, 2)
print(result)

from scipy import optimize
def func(x):
    return x**2 + 3*x + 2
result = optimize.minimize(func, x0=0)
print(result.x)


from scipy import linalg
A = np.array([[1, 2], [3, 4]])
det = linalg.det(A)
print(det)


from scipy import signal
signal_data = [1, 2, 5, 8, 11]
filtered = signal.medfilt(signal_data)
print(filtered)