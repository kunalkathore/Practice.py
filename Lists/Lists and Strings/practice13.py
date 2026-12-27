even_numbers_1 = [2, 4, 6]
even_numbers_2 = [even_numbers_1, 10]
even_numbers_3 = [12] + [even_numbers_1]

even_numbers_1[2] = 8

print(even_numbers_2)
print(even_numbers_3)