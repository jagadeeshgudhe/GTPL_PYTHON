#51 Constructor, Self, and Comparing Objects
class Computer:
    def __init__(self, name="Jagadeesh", age=25):
        self.name = name
        self.age = age

    def update_age(self):
        self.age += 1

    def compare(self, other):
        return self.age == other.age

c1 = Computer("Jagadeesh", 25)
c2 = Computer("Ravi", 26)

print("Before Update:", c1.age, c2.age)
c1.update_age()
print("After Update:", c1.age)

if c1.compare(c2):
    print("Both objects have same age.")
else:
    print("Objects are different.")
