from binary_tree_node import TreeNode
from dfs_tree_preorder import *

def insert_bst(root, value):
    if not root:
        return TreeNode(value)
    
    if value < root.value:
        root.left = insert_bst(root.left, value)
    else:
        root.right = insert_bst(root.right, value)

    return root

node4 = TreeNode(4, None, None)
node1 = TreeNode(1, None, None)
node6 = TreeNode(6, node4, None)
node3 = TreeNode(3, node1, node6)
node10 = TreeNode(10, None, None)
node8 = TreeNode(8, node3, node10)

#           8
#          / \
#         3  10
#        / \   \
#       1   6  11
#          /
#         4

insert_bst(node8, 5)
preorder(node8) # 8 3 1 6 4 5 10 11
