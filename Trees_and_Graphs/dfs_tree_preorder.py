from binary_tree_node import TreeNode

# Root --> Left --> Right
def preorder(root):
    if not root:
        return
    print(root.value, end= " ")
    preorder(root.left)
    preorder(root.right)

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

preorder(node8) # 8 3 1 6 4 10
