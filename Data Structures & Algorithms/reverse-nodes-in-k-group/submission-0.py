# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode()
        tail = dummy
        counter = 0
        while head is not None:
            node = head
            counts = 0
            while node is not None and counts < k:
                node = node.next
                counts += 1
            if counts < k:
                tail.next = head
                break
            else:
                n = 0
                prev = None
                group_tail = head
                while n < k:
                    nxt = head.next
                    head.next = prev
                    prev = head
                    head = nxt
                    n += 1
                tail.next = prev
                tail = group_tail

        return dummy.next
            