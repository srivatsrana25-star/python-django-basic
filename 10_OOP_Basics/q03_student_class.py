# 3. Create a Student class with a method to calculate average marks.


class Student:
    def __init__(self, name: str, marks: list[float]):
        self.name = name
        self.marks = marks

    def calculate_average(self) -> float:
        if not self.marks:
            return 0.0
        return sum(self.marks) / len(self.marks)

    def display(self) -> None:
        print(f"Student: {self.name}")
        print(f"Marks: {self.marks}")
        print(f"Average Marks: {self.calculate_average():.2f}")


if __name__ == "__main__":
    student = Student("Priya", [88, 92, 79, 95, 86])
    student.display()
