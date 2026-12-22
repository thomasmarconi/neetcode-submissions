# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if root is None:
            return root
        self.invert(root)
        return root

    def invert(self, node):
        if (node is None or node.left is None and node.right is None):
            return
        temp_left = node.left
        node.left = node.right
        node.right = temp_left

        self.invert(node.left)
        self.invert(node.right)