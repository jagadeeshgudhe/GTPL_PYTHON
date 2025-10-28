#52 Types of Variables
class Car:
    wheels = 4

    def __init__(self, brand, mileage):
        self.brand = brand
        self.mileage = mileage

car1 = Car("Jagadeesh BMW", 12)
car2 = Car("Jagadeesh Benz", 15)

car1.mileage = 10
Car.wheels = 5

print(car1.brand, car1.mileage, car1.wheels)
print(car2.brand, car2.mileage, car2.wheels)
