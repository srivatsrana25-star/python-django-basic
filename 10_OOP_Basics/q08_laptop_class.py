# 8. Create a Laptop class with a method to apply discounts on price.


class Laptop:
    def __init__(self, brand: str, model: str, price: float):
        self.brand = brand
        self.model = model
        self.price = price

    def apply_discount(self, percent: float) -> float:
        if not 0 <= percent <= 100:
            raise ValueError("Discount percentage must be between 0 and 100.")
        discount_amount = self.price * (percent / 100)
        self.price -= discount_amount
        return self.price


if __name__ == "__main__":
    laptop = Laptop("Dell", "Inspiron 15", 60000)
    print(f"Original price of {laptop.brand} {laptop.model}: ₹{laptop.price:,.2f}")
    final_price = laptop.apply_discount(15)
    print(f"Price after 15% discount: ₹{final_price:,.2f}")
