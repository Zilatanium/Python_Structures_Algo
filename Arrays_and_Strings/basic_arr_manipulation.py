arr = [10, 20, 30, 40]

# Access
print(arr[0]) # 10
print(arr[-1]) # 40

# Insert
arr.append(50) # O(1) amortized
arr.insert(2, 25) # O(n)

# Update
arr[1] = 15

# Delete
arr.pop() # removes last
arr.remove(25) # removes value
del arr[0] # removes by index

print(arr)