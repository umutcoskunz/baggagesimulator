class LinkedListNode:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def add(self, data):
        if self.contains(data):
            return
        new = LinkedListNode(data)
        new.next = self.head
        self.head = new

    def contains(self, data):
        current = self.head
        while current:
            if current.data == data:
                return True
            current = current.next
        return False

    def list_all(self):
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result
