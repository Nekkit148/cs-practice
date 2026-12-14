import numpy as np


def make_table(rows: int, columns: int) -> list[list[int]]:
    return np.arange(rows * columns).reshape(rows, columns).tolist()

def rectangle(matrix: list[list[float]], row_start: int, row_stop: int,
              column_start: int, column_stop: int) -> list[list[float]]:
    arr = np.array(matrix)
    return arr[row_start:row_stop, column_start:column_stop].tolist()

def replace_rectangle(matrix: list[list[float]], row_start: int, row_stop: int,
                      column_start: int, column_stop: int,
                      value: float) -> list[list[float]]:
    arr = np.array(matrix).copy()
    arr[row_start:row_stop, column_start:column_stop] = value
    return arr.tolist()

def matrix_vector_product(matrix: list[list[float]],
                          vector: list[float]) -> list[float]:
    a = np.array(matrix)
    v = np.array(vector)
    return (a @ v).tolist()

def matrix_multiply(left: list[list[float]],
                    right: list[list[float]]) -> list[list[float]]:
    a = np.array(left)
    b = np.array(right)
    return (a @ b).tolist()

def transpose_matrix(matrix: list[list[float]]) -> list[list[float]]:
    return np.array(matrix).T.tolist

def solve_system(matrix: list[list[float]],
                 vector: list[float]) -> list[float]:
    a = np.array(matrix)
    b = np.array(vector)
    x = np.linalg.solve(a, b)
    return np.round(x, 6).tolist()

def tensor_channel_mean(tensor: list) -> list:
    arr = np.array(tensor)
    return np.round(arr.mean(axis=-1), 6).tolist()

def point_distance(first: list[float], second: list[float]) -> float:
    a = np.array(first)
    b = np.array(second)
    return float(np.round(np.linalg.norm(a - b), 6))
