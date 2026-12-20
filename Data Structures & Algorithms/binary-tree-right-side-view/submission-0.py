# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        levels = []
        right_side = []
        level = 0
        self.levelRight(root, levels, level)
        for level in levels:
            right_side.append(level[-1])
        return right_side
    def levelRight(self, root, levels, level):
        if not root:
            return None
        if level >= len(levels):
            levels.append([])
        levels[level].append(root.val)
        self.levelRight(root.left, levels, level+1)
        self.levelRight(root.right, levels, level+1)
