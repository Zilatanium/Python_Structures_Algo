from binary_tree_node import TreeNode

# Left --> Right --> Root
def postorder(root):
    if not root:
        return
    postorder(root.left)
    postorder(root.right)
    print(root.value, end = " ")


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

postorder(node8) # 1 4 6 3 10 8