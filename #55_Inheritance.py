#55 Inheritance
class Father:
    def feature1(self):
        print("Feature 1 working - Jagadeesh Father")

    def feature2(self):
        print("Feature 2 working - Jagadeesh Father")

class Son(Father):
    def feature3(self):
        print("Feature 3 working - Jagadeesh Son")

    def feature4(self):
        print("Feature 4 working - Jagadeesh Son")

s1 = Son()
s1.feature1()
s1.feature3()
