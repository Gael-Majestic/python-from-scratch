# Lecture 22 - inheritance: inherited, overridden and extended methods, super(), lookup order.
# Run:  python lectures/22-oop-inheritance-and-polymorphism/examples/inheritance_basics.py


class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def monthly_pay(self):
        return round(self.salary / 12, 2)

    def describe(self):
        return f"{self.name}, employee"


class Manager(Employee):  # a Manager IS AN Employee
    def __init__(self, name, salary):
        super().__init__(name, salary)  # the parent sets name and salary
        self.team = []  # the new part

    def add_to_team(self, employee):  # new: only managers have it
        self.team.append(employee)

    def describe(self):  # overridden: replaces Employee.describe
        return f"{self.name}, manager of {len(self.team)}"


class Intern(Employee):
    def __init__(self, name, salary, end_date):
        super().__init__(name, salary)
        self.end_date = end_date

    def describe(self):  # extended: the parent's text plus more
        return super().describe() + f" (intern until {self.end_date})"

    def monthly_pay(self):  # overridden: interns get a fixed stipend
        return 4500.0


boss = Manager("Thandi", 900_000)
amara = Employee("Amara", 420_000)
ben = Intern("Ben", 0, "2027-01-31")
boss.add_to_team(amara)
boss.add_to_team(ben)

print(f"{'object':<8}{'class':<10}{'describe()':<42}monthly_pay()")
for person in [amara, boss, ben]:
    print(f"{person.name:<8}{type(person).__name__:<10}{person.describe():<42}{person.monthly_pay():>10,.2f}")

print("\nWhere each method was found (the method resolution order):")
print(f"  Manager.__mro__ = {[cls.__name__ for cls in Manager.__mro__]}")
for name in ["describe", "monthly_pay", "add_to_team"]:
    owner = next(cls.__name__ for cls in Manager.__mro__ if name in vars(cls))
    print(f"  boss.{name:<12} -> found in {owner}")

print("\nA Manager is an Employee (but not the other way round):")
print(f"  isinstance(boss, Employee) = {isinstance(boss, Employee)}")
print(f"  isinstance(amara, Manager) = {isinstance(amara, Manager)}")
print(f"  issubclass(Intern, Employee) = {issubclass(Intern, Employee)}")


class ForgetfulManager(Employee):
    def __init__(self, name, salary):
        self.team = []  # forgot super().__init__(name, salary)


print("\nForgetting super().__init__:")
try:
    ForgetfulManager("Chen", 500_000).monthly_pay()
except AttributeError as error:
    print(f"  ForgetfulManager(...).monthly_pay() -> AttributeError: {error}")

assert boss.monthly_pay() == 75000.0 and boss.describe() == "Thandi, manager of 2"
assert ben.describe() == "Ben, employee (intern until 2027-01-31)" and ben.monthly_pay() == 4500.0
assert [c.__name__ for c in Manager.__mro__] == ["Manager", "Employee", "object"]
