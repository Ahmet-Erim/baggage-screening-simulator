from collections import deque

class PassengerQueue:
    def __init__(self):
        self.queue = deque()

    def enqueue(self, passenger):
        self.queue.append(passenger)

    def dequeue(self):
        if not self.is_empty():
            return self.queue.popleft()
        return None

    def is_empty(self):
        return len(self.queue) == 0 