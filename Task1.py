import numpy as np

#1D array from 1 to 10
arr1 = np.arange(1, 11)

#2D array of shape (3, 3)
arr2 = np.arange(1, 10).reshape(3, 3)

#Array from a list
arr3 = np.array([10, 20, 30, 40, 50])

#Printing 1D Array
print("1D Array:", arr1)
print("Shape:", arr1.shape)
print("Data Type:", arr1.dtype)

#Printing 2D Array
print("\n2D Array:\n", arr2)
print("Shape:", arr2.shape)
print("Data Type:", arr2.dtype)

#Printing List Array
print("\nList Array:", arr3)
print("Shape:", arr3.shape)
print("Data Type:", arr3.dtype)



