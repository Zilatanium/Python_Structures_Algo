from binary_tree_node import TreeNode

# Left --> Root --> Right
def inorder(root):
    if not root:
        return
    inorder(root.left)
    print(root.value, end=" ")
    inorder(root.right)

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

inorder(node8) # 1 3 4 6 8 10

# In a BST, inorder tranversal gives sorted order