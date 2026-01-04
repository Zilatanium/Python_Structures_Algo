# Must be done in a sorted array
def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        elif arr[mid] > target:
            right = mid - 1
    return - 1

nums = [1, 2, 3, 4, 5, 6, 7, 8, 9]
print(binary_search(nums, 7)) # Output: 6

# Time Complexity: O(log n)