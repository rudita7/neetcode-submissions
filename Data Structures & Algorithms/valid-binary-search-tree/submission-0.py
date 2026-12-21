# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        valid = self.is_BST(root, lo=float('-inf'), hi=float('inf'))
        return valid
    def is_BST(self, root, lo, hi):
        if not root:
            return True
        if not(lo < root.val < hi):
            return False
        left = self.is_BST(root.left, lo, root.val)
        right = self.is_BST(root.right, root.val, hi)
        return left and right
        