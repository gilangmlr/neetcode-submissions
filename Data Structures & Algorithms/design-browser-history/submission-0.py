class ListNode:
    def __init__(self, val=None, prev=None, next=None):
        self.val = val
        self.prev = prev
        self.next = next

class BrowserHistory:

    def __init__(self, homepage: str):
        self.head = ListNode(homepage)
        self.active = self.head
        

    def visit(self, url: str) -> None:
        self.print(f'visit start {url}')
        active = self.active

        node = ListNode(url)

        active.next = node
        node.prev = active

        self.active = node
        self.print(f'visit end {url}')
        

    def back(self, steps: int) -> str:
        curr = self.active
        self.print(f'back start {steps} {curr.val}')
        for _ in range(steps):
            if curr.prev is None:
                break
            curr = curr.prev

        self.active = curr
        self.print(f'back end {steps} {curr.val}')
        return curr.val
        

    def forward(self, steps: int) -> str:
        curr = self.active
        i = 0
        self.print(f'forward start {steps} {curr.val}')
        for _ in range(steps):
            if curr.next is None:
                break
            curr = curr.next
        self.active = curr
        self.print(f'forward end {steps} {curr.val}')
        return curr.val
    
    def print(self, prefix: str):
        curr = self.head
        arr = []
        while curr:
            arr.append(curr.val)
            curr = curr.next
        print(prefix, arr)

        


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)