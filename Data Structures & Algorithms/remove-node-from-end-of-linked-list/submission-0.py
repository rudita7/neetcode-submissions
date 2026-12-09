# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        count = 0
        temp = head
        while temp is not None:
            count += 1
            temp = temp.next
        curr = head
        counter = 0
        match = (count-n)+1
        dummy = ListNode()
        prev = dummy
        head2 = dummy
        while curr is not None:
            counter += 1
            if counter == match -1:
                prev = curr
            if counter == match:
                nxt = curr.next
                curr.next = None
                prev.next = nxt
                curr = nxt
                continue
            dummy.next = curr
            dummy = dummy.next
            curr = curr.next
        return head2.next