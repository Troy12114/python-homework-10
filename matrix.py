matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
print("Исходная матрица:")
for row in matrix:
    print(row)
diagonal_sum = 0
for i in range(3):
    diagonal_sum += matrix[i][i]
print(f"\nСумма элементов главной диагонали: {diagonal_sum}")
transposed = []
for j in range(3):
    new_row = []
    for i in range(3):
        new_row.append(matrix[i][j])
    transposed.append(new_row)
print("\nТранспонированная матрица:")
for row in transposed:
    print(row)