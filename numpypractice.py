import numpy as np
a = np.array([2,4,6,8,10])
print(np.shape(a))
print(np.ndim(a))
print(np.size(a))

import numpy as np
A = np.array([
    [1, 2, 3],
    [4, 5, 6]
])
print(np.shape(A))
print(np.transpose(A))

import numpy as np
a = np.eye(3)
print(a)

import numpy as np
A = np.array([
    [1, 2],
    [3, 4]
])
product = 3 * A
print(product)

import numpy as np
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
add = A + B
print(add)

import numpy as np
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
multiply = A @ B
print(multiply)

import numpy as np
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
multiply = np.matmul(A, B)
print(multiply)

import numpy as np
A = np.array([2, 3, 4])
B = np.array([5, 6, 7])
dot_product = np.dot(A, B)
print(dot_product)

import numpy as np
A = np.ones((2, 3))
B = np.ones((3, 4))
C = np.ones((2, 4))
D = np.ones((4, 3))
print(A)
print(B)
print(C)
print(D)
product_ab = A @ B
product_cd = C @ D
print(product_ab)
print(product_cd)
print(np.shape(product_ab))
print(np.shape(product_cd))

import numpy as np
A = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

B = np.array([
    [7, 8],
    [9, 10],
    [11, 12]
])
product = A @ B
print(product)
print(np.shape(product))