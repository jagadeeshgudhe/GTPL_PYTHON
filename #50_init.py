#50 The init Method
class Computer:
    def __init__(self, brand, ram, storage):
        self.brand = brand
        self.ram = ram
        self.storage = storage

    def show(self):
        print(f"{self.brand} Laptop – {self.ram}GB RAM, {self.storage}GB SSD")

laptop1 = Computer("JagadeeshBook", 16, 512)
laptop2 = Computer("Dell", 8, 256)

laptop1.show()
laptop2.show()
