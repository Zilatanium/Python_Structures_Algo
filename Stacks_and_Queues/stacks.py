# LIFO
stack = []

# Push
stack.append(1)
stack.append(2)
stack.append(3)

# Pop
top = stack.pop()

# Peek
peek = stack[-1] if stack else None
print(stack, top, peek)

print(stack, top, peek)

# O(1) for append and pop