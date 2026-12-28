# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeTwoLists(self, list1, list2):
            dummy = ListNode()
            tail = dummy
            while list1 is not None and list2 is not None:
                if list1.val <= list2.val:
                    tail.next = list1
                    tail = tail.next
                    list1 = list1.next
                elif list1.val > list2.val:    
                    tail.next = list2
                    tail = tail.next
                    list2 = list2.next
            tail.next = list1 if list1 is not None else list2
            return dummy.next
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if len(lists) == 0:
            return None
        if len(lists) == 1:
            return lists[0]
        
        result = lists[0]
        n = len(lists)
        for i in range(1, n):
            result = self.mergeTwoLists(result, lists[i])

        
        return result

        