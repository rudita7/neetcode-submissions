# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        self.binarytree = []
        self.preorder(root)
        string = " ".join(self.binarytree)
        return string
    def preorder(self, root):
        if not root:
            self.binarytree.append("null")
            return 
        self.binarytree.append(str(root.val))
        self.preorder(root.left)
        self.preorder(root.right)
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        self.index = 0
        tree = self.helper(data, node=None)
        return tree
    def helper(self, data, node):
        decoded = data.split()
        if decoded[self.index] == "null":
            self.index += 1
            return None 
        root_val = decoded[self.index]
        node = TreeNode(int(root_val))
        self.index += 1
        node.left = self.helper(data, node.left)
        node.right = self.helper(data, node.right)
        return node

