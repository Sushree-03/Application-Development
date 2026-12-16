A = [[1, 2],
     [3, 4]]

B = [[5, 6],
     [7, 8]]

result = []

for i in range(2):
    row = []

    for j in range(2):
        sum = 0

        for k in range(2):
            sum = sum + A[i][k] * B[k][j]

        row.append(sum)

    result.append(row)

print(result)