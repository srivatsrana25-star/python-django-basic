# 10. Demonstrate the use of super() in inheritance.


class Animal:
    def __init__(self, species: str):
        self.species = species

    def describe(self) -> str:
        return f"Species: {self.species}"


class Bird(Animal):
    def __init__(self, species: str, can_fly: bool):
        super().__init__(species)
        self.can_fly = can_fly

    def describe(self) -> str:
        flight_status = "can fly" if self.can_fly else "cannot fly"
        return f"{super().describe()} | This bird {flight_status}."


if __name__ == "__main__":
    eagle = Bird("Eagle", True)
    penguin = Bird("Penguin", False)
    print(eagle.describe())
    print(penguin.describe())
