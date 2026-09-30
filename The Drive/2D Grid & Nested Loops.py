number_grid=[
    [1,2,3],
    [4,5,6],
    [7,8,9],
    [10,11,12]
]
print(number_grid[3][2])

for row in number_grid:
    print(row)

for row in number_grid:
    for col in row:
        print(col)

for row in number_grid:
    print(row)
    for col in row:
        print(col)