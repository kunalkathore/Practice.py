list_a = [1, 2, 3, 4, 5, 6, -7, -8, -9, -10]
length = len(list_a)
positive_number_count = 0
negative_number_count = 0


for i in range(length):
    if list_a[i] > 0:
        positive_number_count += 1
    else:
        negative_number_count += 1

print(str(positive_number_count) +'\n' + str(negative_number_count))