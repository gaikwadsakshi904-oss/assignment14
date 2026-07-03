# Import NumPy
import numpy as np

# Generate a 6x6 matrix with random numbers
arr = np.random.randn(6, 6)

# Print the matrix
print("Original Matrix:")
print(arr)

# Print shape
print("\nShape:", arr.shape)

# Print size
print("Size:", arr.size)

# Print data type
print("Data Type:", arr.dtype)

# Print index of maximum value
print("\nIndex of Maximum Value:", np.argmax(arr))

# Print index of minimum value
print("Index of Minimum Value:", np.argmin(arr))

# Print top-left 3x3 submatrix
print("\nTop Left 3x3 Submatrix:")
print(arr[:3, :3])

# Replace negative numbers with absolute values
arr[arr < 0] = abs(arr[arr < 0])

# Print modified matrix
print("\nModified Matrix:")
print(arr)

# Print mean
print("\nMean of Modified Matrix:", arr.mean())