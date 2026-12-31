# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        head = dummy
        while list1 is not None and list2 is not None:
            if list1 is None:
                list1_val = float('inf')
            elif list2 is None:
                list2_val = float('inf')
            else:
                list1_val = list1.val
                list2_val = list2.val
            if list1_val <= list2_val:
                head.next = list1
                list1 = list1.next
            else:
                head.next = list2
                list2 = list2.next
            head = head.next
        head.next = list1 if list1 is not None else list2
        return dummy.next
