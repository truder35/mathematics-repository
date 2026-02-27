# python matrix
# python doesnot have in built matrix, but it uses a list to work on matrix

x = [[2, 4, 4 ],
     [5, 6, 7]]
print(x)
# this is a 2 by 3 matrix

y = [[3, 4, 5, 6, 7, 7, 4, 7],
     [3, 5, 5, 5, 5, 7, 2, 0],
     [3, 5, 6, 6, 7, 8, 8, 9],
     [2, 2, 2, 2, 5, 0, 0, 2],
     [6,6.7, 7, 8,8,8,0,0,]]
print(y)
# this is a 5 by 8 matrix
A = [[1, 4,5, 12],
     [-5,8,9,0],
     [-6, 7, 11, 19]]
print("A =", A)
print("A[1] = ", A[1])
print("A[1][2] =", A[1][2])
print("A[0][-1] =", A[0][-1])
print("A[-1][3]=", A[-1][3])
# the first bracket is to call the row and the second bracket is to call for a given number
# in a given list

import numpy as np
a = np.array([1, 2, 3])
print(a)
print(type(a))

#  matrix operation
# addition
A = np.array([[2, 4], [5, -5]])
B = np.array([[9,-3], [3, 6]])
C = A + B
print(C)

# subtraction
x = np.array([[2,4], [5, -5]])
y = np.array([[9, -3], [3, 6]])
z = x - y
print(z)

# multiplication
A = np.array([[3, 7], [-3, 0]])
B = np.array([[4, 3], [5, 6]])
C = A * B
print(C)

# multiplication using dot
A = np.array([[3, 7], [-3, 0]])
B = np.array([[4, 3], [5, 6]])
C = A.dot(B)
print(C)

# transpose of matrix
A = np.array([[1, 1], [2, 1], [3, -3]])
print(A.transpose())


# Accessing elements in a column
A = np.array([[1, 4, 5, 12],
              [-5, 8, 9, 0],
              [-6, 7, 11, 19]])
print("A[:,0] =",A[:,0])        
print("A[,-1] =", A[:,3])
print("A[:,-1] =", A[:,3])

#First print is for the first column
# second print is for the fourth column
# third print is for the last column

# slicing of matrix
letters = np.array([1, 3, 5, 7, 9, 7, 5])
# 3rd to 5th elements
print(letters[2:5])
# 1st to 4th elements
print(letters[:-5])
# 6th to last elements
print(letters[5:])



                




      
      
      
      




