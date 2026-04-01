class Student:
    def __init__(self, name, type):
        self.name = name
        self.type = type

    def intro(self):
        print("Hello this is my robot")

    def details(self):
        print("Hello my robot's name is", self.name)
        print("The type of my robot is", self.type)


ob = Student("Wall-E", "farmer-bot")
ob.intro()
ob.details()
