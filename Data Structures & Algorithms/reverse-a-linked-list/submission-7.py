# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None:
            return None

        return self.recurse(None, head)
    
    def recurse(self, prev: Optional[ListNode], curr: ListNode) -> ListNode:
        next = curr.next
        curr.next = prev
        
        if next is None:
            return curr
        
        return self.recurse(curr, next)
