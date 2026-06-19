#task 1;
import numpy as np

# 1D Array
arr1 = np.arange(1, 11)

# 2D Array (3x3)
arr2 = np.arange(1, 10).reshape(3, 3)

# Array from List
arr3 = np.array([10, 20, 30, 40, 50])

print("1D Array:")
print(arr1)
print("Shape:", arr1.shape)
print("Data Type:", arr1.dtype)

print("\n2D Array:")
print(arr2)
print("Shape:", arr2.shape)
print("Data Type:", arr2.dtype)

print("\nArray from List:")
print(arr3)
print("Shape:", arr3.shape)
print("Data Type:", arr3.dtype)
 
#task 2:
import numpy as np

A = np.array([10, 20, 30, 40])
B = np.array([1, 2, 3, 4])

print("Addition:", A + B)
print("Subtraction:", A - B)
print("Multiplication:", A * B)
print("Division:", A / B)
print("Power (A²):", A ** 2)
# Using NumPy functions
print("np.add:", np.add(A, B))
print("np.subtract:", np.subtract(A, B))

#task 3:
import numpy as np

values = np.array([2, 4, 6, 8, 10])

print("Square Root:", np.sqrt(values))
print("Exponential:", np.exp(values))
print("Natural Logarithm:", np.log(values))
print("Sum:", np.sum(values))
print("Cumulative Sum:", np.cumsum(values))

 #task:4
import numpy as np

data = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print("Row-wise Sum:", np.sum(data, axis=1))
print("Column-wise Sum:", np.sum(data, axis=0))
print("Minimum Value:", np.min(data))
print("Maximum Value:", np.max(data))
print("Overall Mean:", np.mean(data))

#task 5:

import numpy as np

marks = np.array([78, 85, 90, 66, 72, 88, 95, 60])

print("Mean:", np.mean(marks))
print("Median:", np.median(marks))
print("Variance:", np.var(marks))
print("Standard Deviation:", np.std(marks))
print("Minimum:", np.min(marks))
print("Maximum:", np.max(marks))
print("Range:", np.max(marks) - np.min(marks))

#task 6:

import numpy as np

marks = np.array([78, 85, 90, 66, 72, 88, 95, 60])

print("Sorted Array:", np.sort(marks))

print("25th Percentile:", np.percentile(marks, 25))
print("50th Percentile:", np.percentile(marks, 50))
print("75th Percentile:", np.percentile(marks, 75))

avg = np.mean(marks)

count = np.sum(marks > avg)

print("Students Above Average:", count)

#task 7:
import numpy as np

sales = np.array([1200, 1500, 900, 2000, 1800, 1700, 1600])

print("Total Weekly Sales:", np.sum(sales))

print("Average Daily Sales:", np.mean(sales))

print("Highest Sales:", np.max(sales))
print("Lowest Sales:", np.min(sales))

print("Standard Deviation:", np.std(sales))

avg_sales = np.mean(sales)

print("Sales Above Average:")
print(sales[sales > avg_sales])
