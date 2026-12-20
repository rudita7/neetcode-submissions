# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        levels = []
        level = 0
        self.dolevelOrder(root, levels, level)
        return levels
    def dolevelOrder(self, root, levels, level):
        if not root:
            return None
        if level >= len(levels):
            levels.append([])
        levels[level].append(root.val)
        self.dolevelOrder(root.left, levels, level+1)
        self.dolevelOrder(root.right, levels, level+1)
