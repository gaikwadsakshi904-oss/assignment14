# Import NumPy
import numpy as np

# Create a 2D array of shape (5, 6) with random integers from 10 to 100
arr = np.random.randint(10, 101, size=(5, 6))

# Print the array
print("Array:")
print(arr)

# Print shape
print("\nShape of the array:", arr.shape)

# Print total number of elements
print("Size of the array:", arr.size)

# Print data type
print("Data Type:", arr.dtype)