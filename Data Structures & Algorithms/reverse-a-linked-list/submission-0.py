# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        curr = head
        while curr is not None:
            nxt = curr.next      # save the rest of the list before we overwrite curr.next
            curr.next = prev     # reverse the pointer: curr now points back to prev
            prev = curr          # advance prev to where curr just was
            curr = nxt           # advance curr to the node we saved
        return prev