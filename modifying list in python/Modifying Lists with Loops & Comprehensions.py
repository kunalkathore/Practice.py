numbers = [1, 2, 3, 4, 5]

# Option A: Loop with enumerate() to modify elements in place
for i, val in enumerate(numbers):
    numbers[i] = val * 10
print(numbers)  # [10, 20, 30, 40, 50]

# Option B: Slice assignment with a list comprehension (modifies in place without creating a new reference)
numbers[:] = [x + 5 for x in numbers if x > 20]
print(numbers)  # [35, 45, 55]
