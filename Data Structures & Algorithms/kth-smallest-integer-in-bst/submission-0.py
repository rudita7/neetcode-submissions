# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.smallest = []
        self.findsmall(root)
        smallest = sorted(self.smallest)
        answer = smallest[k-1]
        return answer
    def findsmall(self, root):
        if not root:
            return None
        self.smallest.append(root.val)
        self.findsmall(root.left)
        self.findsmall(root.right)
