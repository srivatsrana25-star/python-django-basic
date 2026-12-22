# 3. Implement method overriding in a base and derived class.


class Employee:
    def __init__(self, name: str):
        self.name = name

    def role(self) -> str:
        return f"{self.name} is a general employee."


class Manager(Employee):
    def role(self) -> str:
        return f"{self.name} is a manager leading a team."


if __name__ == "__main__":
    emp = Employee("Neha")
    mgr = Manager("Vikram")
    print(emp.role())
    print(mgr.role())
