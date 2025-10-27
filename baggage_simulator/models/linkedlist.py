class Node:
    def __init__(self, passenger_id):
        self.passenger_id = passenger_id
        self.next = None

class BlackList:
    def __init__(self):
        self.head = None

    def add(self, passenger_id):
        new_node = Node(passenger_id)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def search(self, passenger_id):
        current = self.head
        while current:
            if current.passenger_id == passenger_id:
                return True
            current = current.next
        return False 