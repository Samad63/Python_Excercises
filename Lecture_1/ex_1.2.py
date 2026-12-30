
import timeit
import numpy as np

# Pure Python function
def python_sum():
    return sum(i * i for i in range(1, 1000001))

# NumPy function
def numpy_sum():
    numbers = np.arange(1, 1000001)
    return np.sum(numbers ** 2)

# Measure execution time
python_time = timeit.timeit(python_sum, number=5)
numpy_time = timeit.timeit(numpy_sum, number=5)

print("Python result:", python_sum())
print("NumPy result:", numpy_sum())

print("\nPython execution time:", python_time / 5)
print("NumPy execution time:", numpy_time / 5)
