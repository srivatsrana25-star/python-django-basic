# 1. Create a Car class with attributes like brand, model, and speed, and methods to accelerate/brake.


class Car:
    def __init__(self, brand: str, model: str, speed: int = 0):
        self.brand = brand
        self.model = model
        self.speed = speed

    def accelerate(self, increment: int = 10) -> None:
        self.speed += increment
        print(f"{self.brand} {self.model} accelerated to {self.speed} km/h.")

    def brake(self, decrement: int = 10) -> None:
        self.speed = max(0, self.speed - decrement)
        print(f"{self.brand} {self.model} slowed down to {self.speed} km/h.")


if __name__ == "__main__":
    car = Car("Toyota", "Corolla")
    car.accelerate(30)
    car.accelerate(20)
    car.brake(15)
    car.brake(50)
