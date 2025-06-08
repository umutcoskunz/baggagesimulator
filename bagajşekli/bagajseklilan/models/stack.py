class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        return self.items.pop() if self.items else None

    def peek_all(self):
        return list(reversed(self.items))

    def clear(self):
        self.items.clear()
