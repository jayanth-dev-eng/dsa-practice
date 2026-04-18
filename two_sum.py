# Problem: Two Sum
# Given an array of numbers, return indices of two numbers that add up to target

def two_sum(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        diff = target - num
        if diff in seen:
            return [seen[diff], i]
        seen[num] = i

# Test
print(two_sum([2, 7, 11, 15], 9))  # Output: [0, 1]