nums = [10, 20, 30]

# append(): Adds a single element to the end
nums.append(40)                # [10, 20, 30, 40]

# insert(index, item): Inserts an element at a specific position
nums.insert(1, 15)             # [10, 15, 20, 30, 40]

# extend(iterable): Appends all items from another list, tuple, or set
nums.extend([50, 60])          # [10, 15, 20, 30, 40, 50, 60]

# += operator: Works just like extend() in place
nums += [70, 80]               # [10, 15, 20, 30, 40, 50, 60, 70, 80]



