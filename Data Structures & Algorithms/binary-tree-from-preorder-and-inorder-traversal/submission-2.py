# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
import sys
sys.setrecursionlimit(5000)
class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        self.pre_index = 0
        self.count = {}
        for i, num in enumerate(inorder):
            self.count[num] = i
        tree = self.build(preorder, inorder, lo=0, hi=len(inorder)-1)
        return tree
    def build(self, preorder, inorder, lo, hi):
        if lo > hi:
            return None
        root_val = preorder[self.pre_index]
        root = TreeNode(root_val)
        mid = self.count[root_val]
        self.pre_index += 1
        root.left = self.build(preorder, inorder, lo, mid-1)
        root.right = self.build(preorder, inorder, mid+1, hi)
        return root