# 10. Create a Shop class with a method to add and list products.


class Shop:
    def __init__(self, name: str):
        self.name = name
        self.products: list[dict] = []

    def add_product(self, name: str, price: float, stock: int = 1) -> None:
        self.products.append({"name": name, "price": price, "stock": stock})
        print(f"Added '{name}' to {self.name}.")

    def list_products(self) -> None:
        print(f"\nProducts in {self.name}:")
        if not self.products:
            print("  No products available.")
            return
        for idx, item in enumerate(self.products, start=1):
            print(f"  {idx}. {item['name']} - ₹{item['price']:.2f} (Stock: {item['stock']})")


if __name__ == "__main__":
    shop = Shop("Tech Corner")
    shop.add_product("Wireless Mouse", 699, 15)
    shop.add_product("Mechanical Keyboard", 2499, 8)
    shop.add_product("USB-C Hub", 1299, 10)
    shop.list_products()
