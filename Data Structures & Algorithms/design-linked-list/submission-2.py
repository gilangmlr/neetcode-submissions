class ListNode:
    def __init__(self, val: Optional[int] = None):
        self.val = val
        self.next = None
        self.prev = None

class MyLinkedList:

    def __init__(self):
        self.size = 0
        self.headHandle = ListNode()
        self.tailHandle = ListNode()

        self.headHandle.next = self.tailHandle
        self.tailHandle.prev = self.headHandle
        

    def get(self, index: int) -> int:
        if index > self.size - 1 or index < 0:
            return -1
        i = 0
        curr = self.headHandle.next
        while i < index:
            curr = curr.next
            i += 1
        return curr.val
        

    def addAtHead(self, val: int) -> None:
        self.printList(f"addAtHead start {val}")

        head = self.headHandle.next
        node = ListNode(val)
        
        node.next = head
        node.prev = self.headHandle

        self.headHandle.next = node

        if head:
            head.prev = node

        self.size = self.size + 1

        self.printList('addAtHead end')
        
        

    def addAtTail(self, val: int) -> None:
        self.printList(f"addAtTail start {val}")

        tail = self.tailHandle.prev
        node = ListNode(val)
        
        node.next = self.tailHandle
        node.prev = tail

        self.tailHandle.prev = node

        if tail:
            tail.next = node

        self.size = self.size + 1

        self.printList('addAtTail end')
        

    def addAtIndex(self, index: int, val: int) -> None:
        self.printList(f"addAtIndex start {index} {val} {self.size}")

        if index > self.size or index < 0:
            return None
        i = 0
        curr = self.headHandle.next
        while i < index:
            curr = curr.next
            i += 1
        
        prev = curr.prev
        
        node = ListNode(val)
        
        node.next = curr
        curr.prev = node

        node.prev = prev
        if prev:
            prev.next = node

        self.size = self.size + 1

        self.printList('addAtIndex end')
        

    def deleteAtIndex(self, index: int) -> None:
        if index > self.size - 1 or index < 0:
            return None
        i = 0
        curr = self.headHandle.next
        while i < index:
            curr = curr.next
            i += 1
        
        prev = curr.prev
        next = curr.next

        if prev:
            prev.next = next
        
        if next:
            next.prev = prev

        self.size = self.size - 1

        self.printList('deleteAtIndex end')
    
    def printList(self, prefix: str) -> None:
        curr = self.headHandle
        arr = []
        while curr:
            arr.append(curr.val)
            curr = curr.next
        print(prefix, arr)
        


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)