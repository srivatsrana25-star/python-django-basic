# 5. Create an Employee class that displays salary details.


class Employee:
    def __init__(self, emp_id: int, name: str, base_salary: float, bonus: float = 0.0):
        self.emp_id = emp_id
        self.name = name
        self.base_salary = base_salary
        self.bonus = bonus

    def total_salary(self) -> float:
        return self.base_salary + self.bonus

    def display_salary_details(self) -> None:
        print(f"Employee ID  : {self.emp_id}")
        print(f"Name         : {self.name}")
        print(f"Base Salary  : ₹{self.base_salary:,.2f}")
        print(f"Bonus        : ₹{self.bonus:,.2f}")
        print(f"Total Salary : ₹{self.total_salary():,.2f}")


if __name__ == "__main__":
    emp = Employee(101, "Rohan Sharma", 55000, 8000)
    emp.display_salary_details()
