import numpy as np
import time

print("===== NUMPY OPERATION TASK =====\n")

# Create Arrays of Different Dimensions
print("1. Creating Arrays")

arr_1d = np.array([10, 20, 30, 40])
arr_2d = np.array([[1, 2, 3],
                   [4, 5, 6]])
arr_3d = np.array([[[1, 2], [3, 4]],
                   [[5, 6],[7, 8]]])

print("1D Array:\n", arr_1d)
print("2D Array:\n", arr_2d)
print("3D Array:\n", arr_3d)

# Broadcasting
print("\n3. Broadcasting Example")

matrix = np.array([[1, 2, 3],
                   [4, 5, 6]])

print("Original Matrix:\n", matrix)
print("Matrix + 10:\n", matrix + 10)

# Statistical Function
print("\n4. Statistical Functions")

print("Mean:", np.mean(arr_1d))
print("Median:", np.median(arr_1d))
print("Satandard Deviation:", np.std(arr_1d))
print("Sum:", np.sum(arr_1d))
print("Max:", np.max(arr_1d))
print("Min:", np.min(arr_1d))

# Compare NumPy vs Python List Performance
print("\n5. Performance Comparision")

python_list = list(range(1000000))
numpy_array = np.array(range(1000000))

start = time.time()
python_result = [x * 2 for x in python_list]
end = time.time()
print("Python List Time:", end - start)

start = time.time()
numpy_result = numpy_array * 2
end = time.time()
print("NumPy Array Time:", end - start)


# Generate Random Data
print("\n6. Random Data Generation")

random_array = np.random.rand(3, 3)
print("Random 3x3 Array:\n", random_array)

random_int = np.random.randint(1, 100, size=(3, 3))
print("Random Integers:\n", random_int)


# Optimized Vectorized Calculation
print("\n7. Optimized Vectorized Calculation")

numbers = np.arange(1, 11)
result = numbers ** 2 + 5
print("Vectorized Result:", result)

# Array Structure Visualization
print("Shape:", arr_2d.shape)
print("Dimensions:", arr_2d.ndim)
print("Size:", arr_2d.size)
print("Data Type:", arr_2d.dtype)

print("\n===== TASK COMPLETED SUCCESSFULLY")