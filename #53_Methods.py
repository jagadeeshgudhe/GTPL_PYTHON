#53 Types of Methods
class Student:
    school = "Jagadeesh Academy"

    def __init__(self, m1, m2, m3):
        self.m1 = m1
        self.m2 = m2
        self.m3 = m3

    def avg(self):
        return (self.m1 + self.m2 + self.m3) / 3

    @classmethod
    def get_school(cls):
        return cls.school

    @staticmethod
    def info():
        print("This is Student class of Jagadeesh Academy.")

s1 = Student(60, 70, 80)
s2 = Student(55, 65, 75)

print("Average Marks:", round(s1.avg(), 2))
print("School Name:", Student.get_school())
Student.info()
