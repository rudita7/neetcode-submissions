# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
        prev = None
        head2 = slow.next
        curr = head2
        while curr is not None:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        slow.next = None
        while head is not None and prev is not None:
            nxt = head.next
            nxt2 = prev.next
            head.next = prev
            prev.next = nxt
            head = nxt
            prev = nxt2
        
        
