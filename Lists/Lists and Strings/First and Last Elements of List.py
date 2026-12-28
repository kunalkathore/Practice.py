# approach 1: using list comprehension
n = int(input())
nums = [int(input()) for _ in range(n)]
print(nums[:2] + nums[-2:])




# approach 2: using for loop
n = int(input())
nums = []
for _ in range(n):
    nums.append(int(input()))
print(nums[:2] + nums[-2:])