"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        clones = {}
        temp = head
        while temp is not None:
            clone = Node(temp.val)
            clones[temp] = clone 
            temp = temp.next
        temp = head
        if head == None:
            return None
        clone_head = clones[head]
        while temp is not None:
            clone = clones[temp]
            clone.random = clones[temp.random] if temp.random is not None else None
            clone.next = clones[temp.next] if temp.next is not None else None
            temp = temp.next            
        return clone_head