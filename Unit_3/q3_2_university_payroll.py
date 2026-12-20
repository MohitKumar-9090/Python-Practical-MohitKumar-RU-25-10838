# Name: Mohit Kumar | Roll Number: RU-25-10838 | Unit: 3 | Question Number: 3.2
"""University payroll report using inheritance, overriding, and polymorphism."""


class Employee:
    """Base employee class shared by every university employment type."""

    def __init__(self, emp_id: str, name: str, department: str, base_salary: float):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = float(base_salary)

    def calculate_salary(self) -> float:
        """Return the base monthly salary."""
        return self.base_salary

    def display_info(self) -> str:
        """Return common employee details."""
        return f"{self.emp_id:<7} {self.name:<18} {self.department:<14}"


class FullTimeEmployee(Employee):
    """Full-time employee paid base salary plus HRA, DA, and bonus."""

    def __init__(
        self,
        emp_id: str,
        name: str,
        department: str,
        base_salary: float,
        hra_rate: float,
        da_rate: float,
        bonus: float,
    ):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_rate = hra_rate
        self.da_rate = da_rate
        self.bonus = bonus

    def calculate_salary(self) -> float:
        return self.base_salary * (1 + self.hra_rate + self.da_rate) + self.bonus


class PartTimeEmployee(Employee):
    """Part-time employee paid by hourly rate and monthly hours."""

    def __init__(
        self,
        emp_id: str,
        name: str,
        department: str,
        hourly_rate: float,
        hours_worked: float,
    ):
        super().__init__(emp_id, name, department, hourly_rate)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self) -> float:
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    """Intern paid a fixed stipend adjusted by attendance."""

    def __init__(
        self,
        emp_id: str,
        name: str,
        department: str,
        fixed_stipend: float,
        attendance_factor: float,
    ):
        super().__init__(emp_id, name, department, fixed_stipend)
        self.fixed_stipend = fixed_stipend
        self.attendance_factor = attendance_factor

    def calculate_salary(self) -> float:
        return self.fixed_stipend * self.attendance_factor


def sample_employees() -> list[Employee]:
    """Create a mixed employee list for the monthly polymorphic report."""
    return [
        FullTimeEmployee("FT101", "Dr. Asha Verma", "Computer Science", 60_000, 0.20, 0.12, 8_000),
        FullTimeEmployee("FT102", "Rahul Mehta", "Administration", 45_000, 0.18, 0.10, 4_000),
        PartTimeEmployee("PT201", "Neha Singh", "Mathematics", 850, 48),
        PartTimeEmployee("PT202", "Arjun Patel", "Physics", 900, 42),
        Intern("IN301", "Sara Khan", "Computer Science", 15_000, 1.00),
        Intern("IN302", "Vikram Das", "Research", 15_000, 0.85),
    ]


def print_payroll_report(employees: list[Employee]) -> None:
    """Print salaries through polymorphic method dispatch."""
    print("=" * 78)
    print("                    UNIVERSITY MONTHLY PAYROLL REPORT")
    print("=" * 78)
    print(f"{'ID':<7} {'Name':<18} {'Department':<14} {'Type':<17} {'Monthly Pay':>15}")
    print("-" * 78)
    total_expenditure = 0.0
    for employee in employees:
        salary = employee.calculate_salary()
        total_expenditure += salary
        print(
            f"{employee.display_info()} {type(employee).__name__:<17} "
            f"Rs. {salary:>11,.2f}"
        )
    print("-" * 78)
    print(f"Employees processed: {len(employees)}")
    print(f"Total monthly expenditure: Rs. {total_expenditure:,.2f}")
    print("=" * 78)


if __name__ == "__main__":
    print_payroll_report(sample_employees())
