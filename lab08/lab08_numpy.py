import numpy as np

hours = np.arange(0, 22, 3)
line = np.linspace(0, 1, 5)
zeros = np.zeros(6, dtype=int)
unknown_table = np.full((2, 3), -1)
identity = np.eye(3)

print("=== Задание 1 ===")
print("hours:", hours)
print("shape:", hours.shape, "ndim:", hours.ndim, "size:", hours.size, "dtype:", hours.dtype)
print("line:", line)
print("zeros:", zeros)
print("unknown_table:\n", unknown_table)
print("identity:\n", identity)

print("\n=== Задание 2 ===")
print("3-й элемент:", hours[2])
print("Последний элемент:", hours[-1])
print("Индексы 2-5:", hours[2:6])
print("Каждый второй элемент:", hours[::2])
print("В обратном порядке:", hours[::-1])

temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])

print("\n=== Задание 3 ===")
print("shape:", temperatures.shape, "ndim:", temperatures.ndim, "size:", temperatures.size)
print("2-я строка, 3-й столбец:", temperatures[1, 2])
print("1-я строка:", temperatures[0])
print("Последний столбец:", temperatures[:, -1])
print("Первые 2 строки без 1-го столбца:\n", temperatures[:2, 1:])
print("Центральный фрагмент 2x2 (строки 0-1, столбцы 1-2):\n", temperatures[:2, 1:3])

matrix = np.arange(1, 26).reshape(5, 5)

print("\n=== Задание 4 ===")
first_three_rows = matrix[:3]
last_two_rows = matrix[-2:]
first_two_cols = matrix[:, :2]
mid_slice = matrix[1:4, 2:5]
corner_2x2 = matrix[-2:, -2:]

print("Первые 3 строки:\n", first_three_rows, "shape:", first_three_rows.shape)
print("Последние 2 строки:\n", last_two_rows, "shape:", last_two_rows.shape)
print("Первые 2 столбца:\n", first_two_cols, "shape:", first_two_cols.shape)
print("Строки 1-3, столбцы 2-4:\n", mid_slice, "shape:", mid_slice.shape)
print("Правый нижний 2x2:\n", corner_2x2, "shape:", corner_2x2.shape)

vector = np.array([10, 20, 30, 40, 50])
vector[1:4] = 0

small_matrix = np.arange(1, 10).reshape(3, 3)
small_matrix[0, :] = -1
small_matrix[1:, 1:] = 9

print("\n=== Задание 5 (примеры) ===")
print("vector:", vector)
print("small_matrix:\n", small_matrix)

changed_hours = hours.copy()
changed_hours[2:5] = 99
changed_hours[1::2] = -1

print("\n=== Задание 5 (hours) ===")
print("changed_hours:", changed_hours)
print("hours:", hours)

changed_matrix = matrix.copy()
changed_matrix[1, :] = 0
changed_matrix[:, -1] = -1
changed_matrix[1:4, 1:4] = 100

print("\n=== Задание 5 (matrix) ===")
print("changed_matrix:\n", changed_matrix)
print("matrix:\n", matrix)

numbers = np.arange(12)
table = numbers.reshape(3, 4)
transposed = table.T

print("\n=== Задание 6 ===")
print("numbers shape:", numbers.shape)
print("table shape:", table.shape)
print("transposed shape:", transposed.shape)
