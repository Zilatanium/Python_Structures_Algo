def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

nums = [4, 2, 3, 5, 1]
target = 5

print(linear_search(nums, target)) # Output: 3

# Time Complexity: O(n)