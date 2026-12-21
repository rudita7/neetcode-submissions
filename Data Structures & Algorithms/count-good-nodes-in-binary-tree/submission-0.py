# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        count = 0
        res = float('-inf')
        n = self.findGood(root, res)
        return n
    def findGood(self, root, res):
        if not root:
            return 0
        if root.val >= res:
            good = 1
            res = max(root.val, res)
        else:
            good = 0
        left = self.findGood(root.left, res)
        right = self.findGood(root.right, res)
        return left + right + good 
        
