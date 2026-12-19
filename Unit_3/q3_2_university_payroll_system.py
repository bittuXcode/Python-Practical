# Name: Bittu Kumar
# Roll Number: RU-25-10412
# Unit: Unit 3 - Object-Oriented Programming in Python
# Question Number: 3.2 - University Employee & Payroll System


class Employee:
    """Base Employee class representing university personnel."""

    def __init__(self, emp_id: str, name: str, department: str, base_salary: float) -> None:
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = float(base_salary)

    def calculate_salary(self) -> float:
        return self.base_salary

    def display_info(self) -> str:
        return (
            f"{self.emp_id:<8} | {self.name:<18} | {self.department:<14} | "
            f"{self.__class__.__name__:<18} | Pay: Rs. {self.calculate_salary():>10.2f}"
        )


class FullTimeEmployee(Employee):
    """Full-time faculty/staff adding HRA, DA, and performance bonus."""

    def __init__(
        self,
        emp_id: str,
        name: str,
        department: str,
        base_salary: float,
        hra_pct: float = 20.0,
        da_pct: float = 15.0,
        bonus: float = 5000.0,
    ) -> None:
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct = hra_pct
        self.da_pct = da_pct
        self.bonus = bonus

    def calculate_salary(self) -> float:
        hra = self.base_salary * (self.hra_pct / 100.0)
        da = self.base_salary * (self.da_pct / 100.0)
        return round(self.base_salary + hra + da + self.bonus, 2)


class PartTimeEmployee(Employee):
    """Visiting/part-time instructor paid strictly by hourly_rate * hours_worked."""

    def __init__(
        self,
        emp_id: str,
        name: str,
        department: str,
        hourly_rate: float,
        hours_worked: float,
    ) -> None:
        super().__init__(emp_id, name, department, base_salary=0.0)
        self.hourly_rate = float(hourly_rate)
        self.hours_worked = float(hours_worked)

    def calculate_salary(self) -> float:
        return round(self.hourly_rate * self.hours_worked, 2)


class Intern(Employee):
    """Intern receiving fixed stipend scaled by attendance factor (0.0 to 1.0)."""

    def __init__(
        self,
        emp_id: str,
        name: str,
        department: str,
        stipend: float,
        attendance_factor: float,
    ) -> None:
        if not 0.0 <= attendance_factor <= 1.0:
            raise ValueError("Attendance factor must be between 0.0 and 1.0.")
        super().__init__(emp_id, name, department, base_salary=stipend)
        self.attendance_factor = float(attendance_factor)

    def calculate_salary(self) -> float:
        return round(self.base_salary * self.attendance_factor, 2)


def generate_payroll_report(employees: list[Employee]) -> float:
    """Iterate polymorphically over mixed Employee subclasses and compute total expenditure."""
    print("\n========================================================================================")
    print("                      UNIVERSITY MONTHLY PAYROLL REPORT")
    print("========================================================================================")
    total_expenditure = 0.0
    for emp in employees:
        print(emp.display_info())
        total_expenditure += emp.calculate_salary()
    print("-" * 88)
    print(f"Total Employees: {len(employees)} | Total Monthly Payroll Expenditure: Rs. {total_expenditure:,.2f}")
    print("========================================================================================")
    return total_expenditure


def main() -> None:
    print("==================================================")
    print("   UNIT 3.2: UNIVERSITY EMPLOYEE & PAYROLL")
    print("==================================================")

    staff: list[Employee] = [
        FullTimeEmployee("EMP101", "Dr. Santanu Sasmal", "CSE (AI & ML)", 65000, hra_pct=20, da_pct=15, bonus=8000),
        FullTimeEmployee("EMP102", "Prof. Ananya Verma", "Data Science", 55000, hra_pct=20, da_pct=15, bonus=5000),
        PartTimeEmployee("EMP201", "Rahul Deshmukh", "Lab Instructor", hourly_rate=750, hours_worked=36),
        Intern("EMP301", "Bittu Kumar", "AI Research", stipend=15000, attendance_factor=0.95),
    ]

    while True:
        print("\n1. Generate Polymorphic Monthly Payroll Report")
        print("2. Add Full-Time Employee")
        print("3. Add Part-Time Employee")
        print("4. Add Intern")
        print("5. Exit")

        choice = input("Enter choice (1-5): ").strip()
        try:
            if choice == "1":
                generate_payroll_report(staff)
            elif choice == "2":
                eid = input("Employee ID: ").strip()
                name = input("Name       : ").strip()
                dept = input("Department : ").strip()
                base = float(input("Base Salary: ").strip())
                bonus = float(input("Bonus (Rs.): ").strip())
                staff.append(FullTimeEmployee(eid, name, dept, base, bonus=bonus))
                print("Full-Time Employee added.")
            elif choice == "3":
                eid = input("Employee ID  : ").strip()
                name = input("Name         : ").strip()
                dept = input("Department   : ").strip()
                rate = float(input("Hourly Rate  : ").strip())
                hrs = float(input("Hours Worked : ").strip())
                staff.append(PartTimeEmployee(eid, name, dept, rate, hrs))
                print("Part-Time Employee added.")
            elif choice == "4":
                eid = input("Employee ID      : ").strip()
                name = input("Name             : ").strip()
                dept = input("Department       : ").strip()
                stipend = float(input("Fixed Stipend    : ").strip())
                att = float(input("Attendance (0-1) : ").strip())
                staff.append(Intern(eid, name, dept, stipend, att))
                print("Intern added.")
            elif choice == "5":
                print("Exiting Payroll System. Goodbye!")
                break
            else:
                print("Invalid choice! Select 1-5.")
        except ValueError as ex:
            print(f"Error: {ex}")


if __name__ == "__main__":
    main()
