class Node:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class LinkedList:
    
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def get(self, index: int) -> int:
        if index >= self.size:
            return -1
        current = self.head
        for i in range(index):
            current = current.next
        return current.val

    def insertHead(self, val: int) -> None:
        temp = Node(val)
        if self.size > 0:
            temp.next = self.head
            self.head = temp
        else:
            self.head = temp
            self.tail = temp
        self.size += 1

    def insertTail(self, val: int) -> None:
        temp = Node(val)
        if self.size > 0:
            self.tail.next = temp
        else:
            self.head = temp
        self.tail = temp
        self.size += 1

    def remove(self, index: int) -> bool:
        if index >= self.size:
            return False
        if index == 0:
            self.head = self.head.next
        else:
            prev = self.head
            for i in range(index - 1):
                prev = prev.next
            prev.next = prev.next.next
            if index == self.size - 1:
                self.tail = prev
        self.size -=1
        if self.size == 0:
            self.tail = None
        return True

    def getValues(self) -> List[int]:
        result = []
        current = self.head
        while current is not None:
            result.append(current.val)
            current = current.next
        return result
