# 7. Create a class with private attributes and getter/setter methods.


class Person:
    def __init__(self, name: str, age: int):
        self.__name = name
        self.__age = age

    def get_name(self) -> str:
        return self.__name

    def set_name(self, name: str) -> None:
        if not name.strip():
            raise ValueError("Name cannot be empty.")
        self.__name = name.strip()

    def get_age(self) -> int:
        return self.__age

    def set_age(self, age: int) -> None:
        if age < 0 or age > 150:
            raise ValueError("Age must be between 0 and 150.")
        self.__age = age


if __name__ == "__main__":
    p = Person("Aarav", 21)
    print(f"Name: {p.get_name()}, Age: {p.get_age()}")
    p.set_name("Aarav Patel")
    p.set_age(22)
    print(f"Updated -> Name: {p.get_name()}, Age: {p.get_age()}")
