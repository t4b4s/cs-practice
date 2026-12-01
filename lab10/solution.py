import numpy as np

def make_table(rows,columns):
    a = np.arange(rows * columns).reshape(rows, columns)
    return a.tolist()

def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    a = np.array(matrix)
    return a[row_start:row_stop, column_start:column_stop].tolist()

def replace_rectangle(matrix,row_start,row_stop,column_start,column_stop, value):
    a = np.array(matrix).copy()
    a[row_start:row_stop, column_start:column_stop] = value
    return a.tolist()

def matrix_vector_product(matrix,vector):
    a = np.array(matrix)
    b = np.array(vector)
    return (a @ b).tolist()

def matrix_multiply(left,right):
    a = np.array(left)
    b = np.array(right)
    return (a @ b).tolist()

def transpose_matrix(matrix):
    a = np.array(matrix)
    return a.T.tolist()

def solve_system(matrix,vector):
    a = np.array(matrix)
    b = np.array(vector)
    result = np.linalg.solve(a, b)
    return np.round(result, 6).tolist()

def tensor_channel_mean(tensor):
    a = np.array(tensor)
    return a.mean(axis=-1).tolist()


def point_distance(first, second):
    a = np.array(first)
    b = np.array(second)
    return round(float(np.linalg.norm(a - b)), 6)



mat = make_table(3,4)
mat1 = make_table(4,3)
print(rectangle(mat, 1, 2, 0, 1))
print(mat)
print(replace_rectangle(mat,1,2,0,1,99))
print(matrix_vector_product(mat,[0,1,2,3]))
print(mat, mat1)
print(transpose_matrix(mat))
print(point_distance([1,1], [5,5]))

