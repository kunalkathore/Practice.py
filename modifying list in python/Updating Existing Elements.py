fruits = ["apple", "banana", "cherry", "date"]

# Update a single item by positive or negative index
fruits[1] = "blueberry"        # ['apple', 'blueberry', 'cherry', 'date']
fruits[-1] = "dragonfruit"     # ['apple', 'blueberry', 'cherry', 'dragonfruit']

# Update a range of items using slicing
fruits[0:2] = ["apricot", "blackberry"]
print(fruits)  # ['apricot', 'blackberry', 'cherry', 'dragonfruit']

# Replace a slice with a different number of elements (resizes the list)
fruits[1:3] = ["mango"]
print(fruits)  # ['apricot', 'mango', 'dragonfruit']
