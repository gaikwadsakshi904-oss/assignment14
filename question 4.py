# Import NumPy
import numpy as np

# Create a 1D array from 1 to 24
arr = np.arange(1, 25)

# Print original array
print("Original Array:")
print(arr)

# Reshape into 4 rows and 6 columns
array1 = arr.reshape(4, 6)

print("\nArray of Shape (4,6):")
print(array1)
print("Shape:", array1.shape)

# Reshape into 3 rows and 8 columns
array2 = arr.reshape(3, 8)

print("\nArray of Shape (3,8):")
print(array2)
print("Shape:", array2.shape)

# Reshape into 2 x 3 x 4 (3D Array)
array3 = arr.reshape(2, 3, 4)

print("\nArray of Shape (2,3,4):")
print(array3)
print("Shape:", array3.shape)