# Import NumPy
import numpy as np

# Create a 1D array of 20 random integers between 1 and 50
arr = np.random.randint(1, 51, 20)

# Print the array
print("Array:")
print(arr)

# Print minimum value
print("\nMinimum Value:", arr.min())

# Print index of minimum value
print("Index of Minimum Value:", arr.argmin())

# Print maximum value
print("Maximum Value:", arr.max())

# Print index of maximum value
print("Index of Maximum Value:", arr.argmax())

# Print sum of all elements
print("Sum:", arr.sum())

# Print mean
print("Mean:", arr.mean())

# Print standard deviation
print("Standard Deviation:", arr.std())