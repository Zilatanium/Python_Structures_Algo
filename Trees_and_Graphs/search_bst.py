from binary_tree_node import TreeNode

def search_bst(root, target):
    if not root:
        return False
    if target == root.value:
        return True
    elif target < root.value:
        return search_bst(root.left, target)
    else:
        return search_bst(root.right, target)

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

print(search_bst(node8, 53))