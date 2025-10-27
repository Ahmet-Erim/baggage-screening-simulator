import random

def generate_passenger_items(esya_sayisi):
    """Her eşyanın tehlikeli olma olasılığı %10 olacak şekilde yolcu eşyası üretir."""
    yasakli_esyalar = ["Lighter", "Pocketknife"]
    normal_esyalar = ["Laptop", "Book", "Phone", "Wallet", "Keys", "Watch", "Clothes", "Headphones", "Charger", "Medicine", "Camera"] 
    items = []
    for _ in range(esya_sayisi):
        if random.random() < 0.1:
            esya = random.choice(yasakli_esyalar)
            items.append((esya, True))
        else:
            esya = random.choice(normal_esyalar)
            items.append((esya, False))
    return items 