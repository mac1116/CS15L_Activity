class Dog:
    def __init__ (self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        print("Woof!, Woof!")

    def celebrateBithday(self):
        self.age+=1
        print(f"Happy Birthday! {self.name} is now {self.age} years old.")

    def getInfo(self):
        return f"Dog Name: {self.name}\nAge: {self.age}"
    
if __name__ == "__main__":
    j = Dog("Mac",21)
    j.bark()
    j.celebrateBithday()
    print(j.getInfo())  