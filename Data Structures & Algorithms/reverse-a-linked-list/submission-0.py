# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None:
            return head

        curr = head
        prev = None
        while curr.next is not None:
            print('start', curr.val, curr.next.val)
            next = curr.next
            curr.next = prev
            prev = curr
            curr = next
            nextVal = curr.next.val if curr.next else None
            print('end', curr.val, nextVal)
        curr.next = prev
        return curr
        