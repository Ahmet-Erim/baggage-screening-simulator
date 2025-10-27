class Luggage:
    def __init__(self, items=None):
        self.items = items if items else []

    def add_item(self, item):
        self.items.append(item)

class Item:
    def __init__(self, name, is_dangerous=False):
        self.name = name
        self.is_dangerous = is_dangerous 