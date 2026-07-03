# Import NumPy
import numpy as np

# Create a 4x5 matrix with random integers from 20 to 80
arr = np.random.randint(20, 81, size=(4, 5))

# Print the matrix
print("Matrix:")
print(arr)

# Print minimum value
print("\nMinimum Value:", arr.min())

# Print maximum value
print("Maximum Value:", arr.max())

# Print sum of all elements
print("Sum of All Elements:", arr.sum())

# Print mean
print("Mean:", arr.mean())

# Print standard deviation
print("Standard Deviation:", arr.std())

# Print row-wise sum
print("\nRow-wise Sum:")
print(arr.sum(axis=1))

# Print column-wise sum
print("\nColumn-wise Sum:")
print(arr.sum(axis=0))