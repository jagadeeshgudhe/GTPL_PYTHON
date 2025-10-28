#54 Inner Class
class Student:
    def __init__(self, name, rollno):
        self.name = name
        self.rollno = rollno
        self.lap = self.Laptop()

    def show(self):
        print(self.name, self.rollno)
        self.lap.show()

    class Laptop:
        def __init__(self):
            self.brand = "JagadeeshTech"
            self.cpu = "i7"
            self.ram = 16

        def show(self):
            print(f"Laptop: {self.brand}, {self.cpu}, {self.ram}GB RAM")

s1 = Student("Jagadeesh", 101)
s2 = Student("Ravi", 102)

s1.show()
lap1 = s1.lap
lap2 = s2.lap
print(id(lap1), id(lap2))
