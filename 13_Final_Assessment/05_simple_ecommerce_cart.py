"""Final Assessment 5: Simple E-Commerce Cart System."""

from dataclasses import dataclass

TAX_RATE = 0.05  # 5% GST
COUPONS = {
    "SAVE10": 0.10,  # 10% off
    "WELCOME20": 0.20,  # 20% off
}


@dataclass
class Product:
    product_id: int
    name: str
    category: str
    price: float
    stock: int


CATALOG: dict[int, Product] = {
    1: Product(1, "Wireless Mouse", "Accessories", 699.0, 15),
    2: Product(2, "Mechanical Keyboard", "Accessories", 2499.0, 8),
    3: Product(3, "USB-C Hub", "Accessories", 1299.0, 10),
    4: Product(4, "Laptop Stand", "Workspace", 1499.0, 12),
    5: Product(5, "Noise-Cancelling Headphones", "Audio", 3999.0, 6),
    6: Product(6, "Bluetooth Speaker", "Audio", 1799.0, 9),
    7: Product(7, "Python Crash Course Book", "Books", 799.0, 20),
}


class ShoppingCart:
    def __init__(self) -> None:
        self.items: dict[int, int] = {}  # product_id -> quantity
        self.coupon_code: str | None = None

    def add_item(self, product_id: int, quantity: int) -> None:
        if product_id not in CATALOG:
            raise KeyError("Product ID not found.")
        if quantity <= 0:
            raise ValueError("Quantity must be at least 1.")
        product = CATALOG[product_id]
        current_qty = self.items.get(product_id, 0)
        if current_qty + quantity > product.stock:
            raise ValueError(f"Only {product.stock - current_qty} more unit(s) of '{product.name}' available.")
        self.items[product_id] = current_qty + quantity

    def update_quantity(self, product_id: int, quantity: int) -> None:
        if product_id not in self.items:
            raise KeyError("Product is not in your cart.")
        if quantity <= 0:
            del self.items[product_id]
            return
        product = CATALOG[product_id]
        if quantity > product.stock:
            raise ValueError(f"Only {product.stock} unit(s) in stock.")
        self.items[product_id] = quantity

    def remove_item(self, product_id: int) -> None:
        if product_id not in self.items:
            raise KeyError("Product is not in your cart.")
        del self.items[product_id]

    def apply_coupon(self, code: str) -> float:
        normalized = code.strip().upper()
        if normalized not in COUPONS:
            raise ValueError("Invalid coupon code. Try SAVE10 or WELCOME20.")
        self.coupon_code = normalized
        return COUPONS[normalized]

    def calculate_totals(self) -> tuple[float, float, float, float]:
        subtotal = sum(CATALOG[pid].price * qty for pid, qty in self.items.items())
        discount_rate = COUPONS.get(self.coupon_code, 0.0) if self.coupon_code else 0.0
        discount = subtotal * discount_rate
        taxable = subtotal - discount
        tax = taxable * TAX_RATE
        grand_total = taxable + tax
        return subtotal, discount, tax, grand_total

    def display(self) -> None:
        print("\n=== YOUR CART ===")
        if not self.items:
            print("  (Cart is empty.)")
            return
        for pid, qty in self.items.items():
            p = CATALOG[pid]
            print(f"  #{pid} {p.name:<28} x {qty:<2} @ ₹{p.price:>8,.2f} = ₹{p.price * qty:>9,.2f}")
        subtotal, discount, tax, grand_total = self.calculate_totals()
        print("  " + "-" * 60)
        print(f"  Subtotal : ₹{subtotal:,.2f}")
        if self.coupon_code:
            print(f"  Discount ({self.coupon_code}): -₹{discount:,.2f}")
        print(f"  Tax (5%) : ₹{tax:,.2f}")
        print(f"  TOTAL    : ₹{grand_total:,.2f}")

    def checkout(self) -> None:
        if not self.items:
            print("Your cart is empty. Add items before checking out.")
            return
        self.display()
        confirm = input("\nConfirm checkout? (y/n): ").strip().lower()
        if confirm != "y":
            print("Checkout cancelled.")
            return
        for pid, qty in self.items.items():
            CATALOG[pid].stock -= qty
        print("\nOrder placed successfully! Thank you for shopping with us.")
        self.items.clear()
        self.coupon_code = None


def show_catalog() -> None:
    print("\n=== PRODUCT CATALOG ===")
    print(f"  {'ID':<3} {'Product':<28} {'Category':<12} {'Price':>10} {'Stock':>6}")
    print("  " + "-" * 64)
    for p in CATALOG.values():
        print(f"  {p.product_id:<3} {p.name:<28} {p.category:<12} ₹{p.price:>9,.2f} {p.stock:>5}")


def main() -> None:
    cart = ShoppingCart()
    while True:
        print("\n--- SIMPLE E-COMMERCE CART SYSTEM ---")
        print("1. Browse products")
        print("2. Add product to cart")
        print("3. Update product quantity")
        print("4. Remove product from cart")
        print("5. View cart")
        print("6. Apply coupon code (SAVE10 / WELCOME20)")
        print("7. Checkout")
        print("8. Exit")

        choice = input("Choose an option (1-8): ").strip()
        try:
            if choice == "1":
                show_catalog()
            elif choice == "2":
                show_catalog()
                pid = int(input("Enter product ID: "))
                qty = int(input("Enter quantity: "))
                cart.add_item(pid, qty)
                print(f"Added {qty} x '{CATALOG[pid].name}' to cart.")
            elif choice == "3":
                cart.display()
                pid = int(input("Enter product ID to update: "))
                qty = int(input("Enter new quantity (0 to remove): "))
                cart.update_quantity(pid, qty)
                print("Cart updated.")
            elif choice == "4":
                cart.display()
                pid = int(input("Enter product ID to remove: "))
                cart.remove_item(pid)
                print("Item removed from cart.")
            elif choice == "5":
                cart.display()
            elif choice == "6":
                code = input("Enter coupon code: ")
                rate = cart.apply_coupon(code)
                print(f"Coupon applied! You get {int(rate * 100)}% off.")
            elif choice == "7":
                cart.checkout()
            elif choice == "8":
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Please enter 1-8.")
        except (ValueError, KeyError) as err:
            print(f"Error: {err}")


if __name__ == "__main__":
    main()
