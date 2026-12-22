# 2. Create a class hierarchy for Vehicle -> Car -> ElectricCar.


class Vehicle:
    def __init__(self, brand: str, year: int):
        self.brand = brand
        self.year = year

    def info(self) -> str:
        return f"{self.year} {self.brand}"


class Car(Vehicle):
    def __init__(self, brand: str, year: int, doors: int):
        super().__init__(brand, year)
        self.doors = doors

    def info(self) -> str:
        return f"{super().info()}, {self.doors}-door car"


class ElectricCar(Car):
    def __init__(self, brand: str, year: int, doors: int, battery_kwh: int):
        super().__init__(brand, year, doors)
        self.battery_kwh = battery_kwh

    def info(self) -> str:
        return f"{super().info()}, Battery: {self.battery_kwh} kWh"


if __name__ == "__main__":
    ev = ElectricCar("Tesla", 2025, 4, 75)
    print(ev.info())
