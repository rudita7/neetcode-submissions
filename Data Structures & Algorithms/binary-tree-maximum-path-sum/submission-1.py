# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.best = float('-inf')
        self.findpath(root)
        return self.best
    def findpath(self, root):
        if not root:
            return 0
        left = max(self.findpath(root.left), 0)
        right = max(self.findpath(root.right), 0)
        self.best = max(self.best, left + right + root.val)
        return max(left, right) + root.val
