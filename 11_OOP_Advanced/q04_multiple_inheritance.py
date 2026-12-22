# 4. Demonstrate multiple inheritance with two parent classes.


class Camera:
    def take_photo(self) -> str:
        return "Photo captured!"


class Phone:
    def make_call(self, number: str) -> str:
        return f"Calling {number}..."


class Smartphone(Phone, Camera):
    def __init__(self, model: str):
        self.model = model


if __name__ == "__main__":
    sp = Smartphone("Pixel")
    print(f"Device: {sp.model}")
    print(sp.make_call("+91-9876543210"))
    print(sp.take_photo())
