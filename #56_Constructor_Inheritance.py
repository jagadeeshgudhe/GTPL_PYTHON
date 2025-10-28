#56 Constructor in Inheritance
class Father:
    def __init__(self):
        print("Father constructor")

    def show(self):
        print("Father method")

class Son(Father):
    def __init__(self):
        print("Son constructor")
        super().__init__()

    def display(self):
        print("Son method")

s = Son()
s.show()
