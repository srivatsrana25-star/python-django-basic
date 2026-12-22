# 6. Create a Book class to store title, author, and price, and display details.


class Book:
    def __init__(self, title: str, author: str, price: float):
        self.title = title
        self.author = author
        self.price = price

    def display_details(self) -> None:
        print(f"Title  : {self.title}")
        print(f"Author : {self.author}")
        print(f"Price  : ₹{self.price:.2f}")


if __name__ == "__main__":
    book = Book("Python Crash Course", "Eric Matthes", 799.00)
    book.display_details()
