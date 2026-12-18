# ============================================================
# Name: Yash Raj Singh
# Roll Number: RU-25-11631
# Course: B.Tech Computer Science Engineering
# Unit: Unit 3
# Question: Q3.2
# Program: University Employee & Payroll System
# ============================================================
"""University Employee & Payroll System demonstrating OOP polymorphism.

Salary Formulas (Monthly, INR):
    FullTimeEmployee : base_salary + HRA + DA + bonus
        (Defaults: HRA = 20% of base_salary, DA = 10% of base_salary)
    PartTimeEmployee : hourly_rate * hours_worked
    Intern           : fixed_stipend * attendance_factor
        (attendance_factor must be between 0.0 and 1.0 inclusive)
"""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


class Employee:
    """Base class representing a university employee."""

    def __init__(self, emp_id: str, name: str, department: str, base_salary: float) -> None:
        if not emp_id or not emp_id.strip():
            raise ValueError("Employee ID cannot be empty.")
        if not name or not name.strip():
            raise ValueError("Employee name cannot be empty.")
        if not department or not department.strip():
            raise ValueError("Department cannot be empty.")
        if base_salary < 0:
            raise ValueError("Base salary cannot be negative.")

        self.emp_id = emp_id.strip()
        self.name = name.strip()
        self.department = department.strip()
        self.base_salary = float(base_salary)

    def calculate_salary(self) -> float:
        """Calculate and return the employee's monthly salary."""
        return self.base_salary

    def salary_breakdown(self) -> str:
        """Return a human-readable breakdown of salary components."""
        return f"Base: INR {self.base_salary:,.2f}"

    def display_info(self) -> str:
        """Return formatted employee summary."""
        return (
            f"[{self.emp_id}] {self.name:<20} | Dept: {self.department:<18} | "
            f"Type: {self.__class__.__name__:<17} | Net: INR {self.calculate_salary():>10,.2f}"
        )


class FullTimeEmployee(Employee):
    """Full-time university employee with HRA, DA, and bonus."""

    def __init__(
        self,
        emp_id: str,
        name: str,
        department: str,
        base_salary: float,
        hra: float | None = None,
        da: float | None = None,
        bonus: float = 0.0,
    ) -> None:
        super().__init__(emp_id, name, department, base_salary)
        self.hra = float(base_salary * 0.20 if hra is None else hra)
        self.da = float(base_salary * 0.10 if da is None else da)
        self.bonus = float(bonus)

        if self.hra < 0 or self.da < 0 or self.bonus < 0:
            raise ValueError("HRA, DA, and bonus must be non-negative.")

    def calculate_salary(self) -> float:
        """Return total monthly salary: base + HRA + DA + bonus."""
        return self.base_salary + self.hra + self.da + self.bonus

    def salary_breakdown(self) -> str:
        return (
            f"Base: {self.base_salary:,.2f} + HRA: {self.hra:,.2f} + "
            f"DA: {self.da:,.2f} + Bonus: {self.bonus:,.2f}"
        )

    def display_info(self) -> str:
        return f"{super().display_info()} | ({self.salary_breakdown()})"


class PartTimeEmployee(Employee):
    """Part-time university staff paid strictly by hourly rate and hours."""

    def __init__(
        self,
        emp_id: str,
        name: str,
        department: str,
        hourly_rate: float,
        hours_worked: float,
    ) -> None:
        if hourly_rate < 0:
            raise ValueError("Hourly rate cannot be negative.")
        if hours_worked < 0:
            raise ValueError("Hours worked cannot be negative.")
        super().__init__(emp_id, name, department, base_salary=0.0)
        self.hourly_rate = float(hourly_rate)
        self.hours_worked = float(hours_worked)

    def calculate_salary(self) -> float:
        """Return total monthly pay: hourly_rate * hours_worked."""
        return self.hourly_rate * self.hours_worked

    def salary_breakdown(self) -> str:
        return f"Rate: {self.hourly_rate:,.2f}/hr x {self.hours_worked:.1f} hrs"

    def display_info(self) -> str:
        return f"{super().display_info()} | ({self.salary_breakdown()})"


class Intern(Employee):
    """University intern paid a fixed stipend scaled by attendance factor."""

    def __init__(
        self,
        emp_id: str,
        name: str,
        department: str,
        fixed_stipend: float,
        attendance_factor: float,
    ) -> None:
        if fixed_stipend < 0:
            raise ValueError("Fixed stipend cannot be negative.")
        if not (0.0 <= attendance_factor <= 1.0):
            raise ValueError("Attendance factor must be between 0.0 and 1.0.")
        super().__init__(emp_id, name, department, base_salary=fixed_stipend)
        self.fixed_stipend = float(fixed_stipend)
        self.attendance_factor = float(attendance_factor)

    def calculate_salary(self) -> float:
        """Return monthly stipend: fixed_stipend * attendance_factor."""
        return self.fixed_stipend * self.attendance_factor

    def salary_breakdown(self) -> str:
        return (
            f"Stipend: {self.fixed_stipend:,.2f} x "
            f"Attendance: {self.attendance_factor * 100:.1f}%"
        )

    def display_info(self) -> str:
        return f"{super().display_info()} | ({self.salary_breakdown()})"


def generate_payroll_report(employees: list[Employee]) -> float:
    """Generate a polymorphic monthly payroll report and return total expenditure."""
    print("\n" + "=" * 105)
    print("UNIVERSITY MONTHLY PAYROLL REPORT (POLYMORPHIC DISPATCH)")
    print("Institution: Rungta International Skills University (RISU)")
    print("=" * 105)

    total_expenditure = 0.0
    role_counts: dict[str, int] = {}

    for emp in employees:
        # Polymorphic calls: exact overridden method resolved at runtime.
        net_salary = emp.calculate_salary()
        total_expenditure += net_salary
        role = emp.__class__.__name__
        role_counts[role] = role_counts.get(role, 0) + 1
        print(emp.display_info())

    print("-" * 105)
    print(f"Total Employees Processed : {len(employees)}")
    print(f"Breakdown by Category     : {role_counts}")
    print(f"Total Monthly Expenditure : INR {total_expenditure:,.2f}")
    print("=" * 105)
    return total_expenditure


def create_sample_employees() -> list[Employee]:
    """Return a mixed list of Employee subclass objects for demonstration."""
    return [
        FullTimeEmployee("EMP101", "Dr. Ananya Sharma", "Computer Science", 85000, bonus=12000),
        FullTimeEmployee("EMP102", "Prof. Vikram Mehta", "Mathematics", 78000, hra=16000, da=9000, bonus=5000),
        PartTimeEmployee("EMP201", "Rohan Kulkarni", "Computer Science", hourly_rate=650, hours_worked=64),
        PartTimeEmployee("EMP202", "Sneha Verma", "Electronics", hourly_rate=580, hours_worked=50),
        Intern("EMP301", "Yash Raj Singh", "AI & Data Science", fixed_stipend=20000, attendance_factor=0.95),
        Intern("EMP302", "Priya Nair", "Cloud Computing", fixed_stipend=18000, attendance_factor=0.88),
    ]


def main() -> None:
    """Demonstrate inheritance, overriding, and polymorphism in payroll processing."""
    print("=" * 62)
    print("UNIT 3 - Q3.2: UNIVERSITY EMPLOYEE & PAYROLL SYSTEM")
    print("Student: Yash Raj Singh | Roll No: RU-25-11631")
    print("=" * 62)

    staff = create_sample_employees()
    generate_payroll_report(staff)


if __name__ == "__main__":
    main()
