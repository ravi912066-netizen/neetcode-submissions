# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        def maxdept(root):
            if root is None:
                return 0  # Fix here

            left = maxdept(root.left)
            right = maxdept(root.right)

            return 1 + max(left, right)

        return maxdept(root)