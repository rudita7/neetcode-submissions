# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        carry = 0
        dummy = ListNode()
        tail = dummy
        while l1 is not None or l2 is not None or carry != 0:
            if l1 == None:
                l1_val = 0
            else:
                l1_val = l1.val
            if l2 == None:
                l2_val = 0
            else:
                l2_val = l2.val
            number = l1_val + l2_val + carry
            carry = (number)//10
            value = (number) % 10
            tail.next = ListNode(value)
            tail = tail.next
            if l1 == None:
                l1 = ListNode(0)
            l1 = l1.next
            if l2 == None:
                l2 = ListNode(0)
            l2 = l2.next
        return dummy.next
