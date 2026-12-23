# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if list1 is None and list2 is None:
            return None
        if list1 is None:
            return list2
        if list2 is None:
            return list1
        
        head = None
        if list1.val <= list2.val:
            head = list1
            list1 = list1.next
        else:
            head = list2
            list2 = list2.next
        
        curr = head
        while list1 or list2:
            
            if list1 is None:
                curr.next = list2
                list2 = list2.next
                break
            if list2 is None:
                curr.next = list1
                list1 = list1.next
                break
            
            next = None
            if list1.val <= list2.val:
                next = list1
                list1 = list1.next
            else:
                next = list2
                list2 = list2.next
            curr.next = next
            curr = next
            
        return head

            
            
            