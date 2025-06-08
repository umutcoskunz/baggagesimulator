class Baggage:
    def __init__(self, items=None):
        self.items = items or []

    def add_item(self, item):
        self.items.append(item)

    def remove_item(self, item):
        if item in self.items:
            self.items.remove(item)

    def list_items(self):
        return self.items

    def has_dangerous_item(self, check_func):
        return any(check_func(item) for item in self.items)
