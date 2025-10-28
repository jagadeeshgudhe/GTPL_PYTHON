#58 Duck Typing
class Duck:
    def fly(self):
        print("Duck flying")

    def swim(self):
        print("Duck swimming")

class Person:
    def fly(self):
        print("Person flying in plane")

    def swim(self):
        print("Person swimming")

def in_the_sky(obj):
    obj.fly()

def in_the_water(obj):
    obj.swim()

duck = Duck()
person = Person()

in_the_sky(duck)
in_the_water(person)
