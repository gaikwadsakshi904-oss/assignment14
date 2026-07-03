# Import NumPy
import numpy as np

# Create first matrix
A = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

# Create second matrix
B = np.array([
    [9, 8, 7],
    [6, 5, 4],
    [3, 2, 1]
])

# Print both matrices
print("Matrix A:")
print(A)

print("\nMatrix B:")
print(B)

# Element-wise multiplication
# Multiplies corresponding elements
elementwise = A * B

print("\nElement-wise Multiplication:")
print(elementwise)

# Matrix multiplication
# Rows of first matrix are multiplied with columns of second matrix
matrix = A @ B

print("\nMatrix Multiplication:")
print(matrix)