def twoSum(nums, target):
    num_map = {}  # To store number and its index
    for i, num in enumerate(nums):
        complement = target - num
        if complement in num_map:
            return [num_map[complement], i]
        num_map[num] = i
    else:
        return "Target not found"
result = twoSum([2, 7, 11, 15], 9)
print(result)