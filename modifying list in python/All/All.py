# updating list elements
fruits = ["apple", "banana", "cherry"]
fruits[1] = "blueberry"      # ['apple', 'blueberry', 'cherry']
fruits[-1] = "mango"         # ['apple', 'blueberry', 'mango']




# adding new elements to a list
items = ["a", "b"]
items.append("c")            # ['a', 'b', 'c']
items.insert(0, "start")     # ['start', 'a', 'b', 'c']
items.extend(["d", "e"])     # ['start', 'a', 'b', 'c', 'd', 'e']





# removing elements from a list
nums = [10, 20, 30, 40, 20]
nums.remove(20)              # [10, 30, 40, 20]
last = nums.pop()            # last = 20, nums = [10, 30, 40]
del nums[0]                  # [30, 40]
nums.clear()                 # []




# sorting a list
scores = [88, 95, 70, 100]
scores.sort()                # [70, 88, 95, 100]
scores.sort(reverse=True)    # [100, 95, 88, 70]
# Sort by custom rule (e.g., string length)
words = ["apple", "kiwi", "banana"]
words.sort(key=len)          # ['kiwi', 'apple', 'banana']





# reversing a list
letters = ["a", "b", "c"]
letters.reverse()            # ['c', 'b', 'a']





# modifying a list using list comprehensions
nums = [1, 2, 3, 4, 5]
# Double every number in place
nums[:] = [x * 2 for x in nums]               # [2, 4, 6, 8, 10]
# Keep only numbers greater than 5 in place
nums[:] = [x for x in nums if x > 5]          # [6, 8, 10]
