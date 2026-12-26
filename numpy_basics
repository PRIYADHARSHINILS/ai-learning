import numpy as np

numbers = np.array([10, 20, 30, 40, 50])

print(numbers + 5)
print(numbers * 3)
print(numbers.mean())
print(numbers.max())
print(numbers.min())

print("1D Array Example")

arr = np.array([10, 20, 30, 40, 70, 80 ])

print(arr.ndim)   # 1
print(arr.shape)  # (4,)
print(arr.size)
print(arr.dtype)

print("2D Array Example")

arr2d = np.array([
    [20, 5, 85],
    [22, 6, 90],
    [21, 4, 75],
    [79, 89, 00]
])

print(arr2d.ndim)   # 2
print(arr2d.shape)  # (3, 3)
print(arr2d.size)
print(arr2d.dtype)


print("3D Array Example")

arr3D = np.array([
    [[1, 2], [3, 4]],
    [[5, 6], [7, 8]]
])

print(arr3D.ndim)   # 3
print(arr3D.shape)  # (2, 2, 2)
print(arr3D.size)
print(arr3D.dtype)

print("Creating NumPy Arrays ..................................")
arrzero = np.zeros((3, 2))
print(arrzero)

arrarrange = np.arange(2, 12, 3)
print(arrarrange)

arrlinspace = np.linspace(0, 20, 5)
print(arrlinspace)

print("Reshaping NumPy Arrays...........................................................")

reshapearr = np.array([10, 20, 30, 40, 50, 60])

# Question 1
print(reshapearr.reshape(2, 3))

# Question 2
print(reshapearr.reshape(3, -1))

# Question 3
print(reshapearr.reshape(2, 3).flatten())


print("Broadcasting in NumPy>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>")
Abroad = np.array([
    [2, 4, 6],
    [8, 10, 12]
])

Bbroad = np.array([1, 2, 3])

print(Abroad * Bbroad)



data = np.array([
    [70, 80, 90],
    [60, 70, 80],
    [50, 60, 70]
])
print(np.mean(data, axis=0))
print(np.mean(data, axis=1))
print(np.max(data))
print(np.min(data, axis=0))


import numpy as np

print("Matrix Multiplication >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>")
AM = np.array([
    [2, 3],
    [4, 5]
])

BM = np.array([
    [1, 2],
    [3, 4]
])

print(AM*BM)    #Element Wise matrix Multiplication
print(AM@BM)    #Actual Matrix Multiplication, We frequently use this

