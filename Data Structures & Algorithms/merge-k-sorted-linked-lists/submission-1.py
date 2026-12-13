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
        current = lists
        while len(current) > 1:
            merged = []
            i = 0
            while i < len(current):
                if i + 1 < len(current):
                    output = self.mergeTwoLists(current[i], current[i+1])
                    merged.append(output)
                else:
                    merged.append(current[i])
                i += 2
            current = merged
        
        return current[0]

        