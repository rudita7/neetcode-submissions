# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        self.o1 = []
        self.o2 = []
        self.binary1(p, self.o1)
        self.binary1(q, self.o2)
        if self.o1 == self.o2:
            return True
        else: 
            return False
    def binary1(self, root, answer):
       if not root:
        answer.append("null")
        return None
       else:
        answer.append(root.val)
       self.binary1(root.left, answer)
       self.binary1(root.right, answer)
