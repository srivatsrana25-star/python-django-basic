# 8. Create a Teacher and Student class to show inheritance.


class Person:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def introduce(self) -> str:
        return f"My name is {self.name} and I am {self.age} years old."


class Teacher(Person):
    def __init__(self, name: str, age: int, subject: str):
        super().__init__(name, age)
        self.subject = subject

    def teach(self) -> str:
        return f"{self.introduce()} I teach {self.subject}."


class Student(Person):
    def __init__(self, name: str, age: int, grade: str):
        super().__init__(name, age)
        self.grade = grade

    def study(self) -> str:
        return f"{self.introduce()} I am in {self.grade}."


if __name__ == "__main__":
    teacher = Teacher("Dr. Mehta", 40, "Computer Science")
    student = Student("Riya", 21, "8th Semester")
    print(teacher.teach())
    print(student.study())
