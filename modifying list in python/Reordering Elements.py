scores = [88, 95, 70, 100, 82]

# reverse(): Reverses the current order in place
scores.reverse()               # [82, 100, 70, 95, 88]

# sort(): Sorts in ascending order in place
scores.sort()                  # [70, 82, 88, 95, 100]

# sort(reverse=True): Sorts in descending order in place
scores.sort(reverse=True)      # [100, 95, 88, 82, 70]

# sort(key=...): Custom sorting (e.g., by string length)
words = ["banana", "pie", "apple"]
words.sort(key=len)            # ['pie', 'apple', 'banana']
