# Import NumPy
import numpy as np

# Generate marks for 10 students and 5 subjects
marks = np.random.randint(30, 101, size=(10, 5))

# Print marks
print("Student Marks:")
print(marks)

# Calculate total marks
total = marks.sum(axis=1)

# Calculate average marks
average = marks.mean(axis=1)

# Print total and average of each student
print("\nTotal Marks:")
print(total)

print("\nAverage Marks:")
print(average)

# Find student with highest total marks
highest = np.argmax(total)

# Find student with lowest total marks
lowest = np.argmin(total)

print("\nStudent with Highest Total Marks:", highest + 1)
print("Total Marks:", total[highest])

print("\nStudent with Lowest Total Marks:", lowest + 1)
print("Total Marks:", total[lowest])

# Calculate class mean
print("\nClass Mean:", marks.mean())

# Calculate class standard deviation
print("Class Standard Deviation:", marks.std())

# Display marks of top 3 students
sorted_index = np.argsort(total)

top3 = sorted_index[-3:]

print("\nTop 3 Students' Marks:")
print(marks[top3])