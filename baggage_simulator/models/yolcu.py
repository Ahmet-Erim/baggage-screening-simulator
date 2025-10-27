class Passenger:
    def __init__(self, id, name, luggage=None):
        self.id = id
        self.name = name
        self.luggage = luggage if luggage else []

    def add_luggage(self, luggage):
        self.luggage.append(luggage) 