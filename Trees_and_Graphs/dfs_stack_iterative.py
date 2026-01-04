from binary_tree_node import TreeNode

def dfs_iterative(root):
    if not root:
        return
    
    stack = [root]

    while stack:
        node = stack.pop()
        print(node.value, end=" ")

        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)

node4 = TreeNode(4, None, None)
node1 = TreeNode(1, None, None)
node6 = TreeNode(6, node4, None)
node3 = TreeNode(3, node1, node6)
node10 = TreeNode(10, None, None)
node8 = TreeNode(8, node3, node10)

#           8
#          / \
#         3  10
#        / \
#       1   6
#          /
#         4
dfs_iterative(node8) # 8 3 1 6 4 10