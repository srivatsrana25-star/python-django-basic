# 1. Create a base class Animal and subclasses Dog and Cat.


class Animal:
    def __init__(self, name: str):
        self.name = name

    def speak(self) -> str:
        return "Some sound"


class Dog(Animal):
    def speak(self) -> str:
        return "Woof!"


class Cat(Animal):
    def speak(self) -> str:
        return "Meow!"


if __name__ == "__main__":
    dog = Dog("Buddy")
    cat = Cat("Whiskers")
    print(f"{dog.name} says: {dog.speak()}")
    print(f"{cat.name} says: {cat.speak()}")
