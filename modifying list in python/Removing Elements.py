items = ["a", "b", "c", "b", "d", "e"]

# remove(value): Removes the FIRST matching value (raises ValueError if missing)
items.remove("b")              # ['a', 'c', 'b', 'd', 'e']

# pop(index): Removes and RETURNS the item at index (defaults to the last item)
last_item = items.pop()        # Returns 'e' -> ['a', 'c', 'b', 'd']
second_item = items.pop(1)     # Returns 'c' -> ['a', 'b', 'd']

# del statement: Deletes an item by index or a whole slice without returning it
del items[0]                   # ['b', 'd']

# clear(): Removes all items from the list
items.clear()                  # []
