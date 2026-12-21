list_1 = [2, 4, [6, 8]]
list_2 = [12, list_1[2]]

list_3 = list_1[2]
list_3[1] = 10

print(list_1)  # [2, 4, [99, 8]]
print(list_3)  # [12, [99, 8]]