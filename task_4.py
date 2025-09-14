class EmployeeSalary:
    hourly_payment = 400

    def __init__(self, name, hours=None, rest_days=None, email=None):
        self.name = name
        self.hours = hours
        self.rest_days = rest_days
        self.email = email

    @classmethod
    def get_hours(cls, name, hours, rest_days, email):
        if hours is None and rest_days is not None:
            hours = (7 - rest_days) * 8
        return cls(name, hours, rest_days, email)

    @classmethod
    def get_email(cls, name, hours, rest_days, email):
        if email is None:
            email = f"{name}@email.com"
        return cls(name, hours, rest_days, email)

    @classmethod
    def set_hourly_payment(cls, new_payment):
        cls.hourly_payment = new_payment

    def salary(self):
        return self.hours * self.hourly_payment


emp1 = EmployeeSalary.get_hours(name="Alex", hours=40, rest_days=None, email=None)
print(f"Работник: {emp1.name}, Часы: {emp1.hours}, Email: {emp1.email}, ЗП: {emp1.salary()}")

emp2 = EmployeeSalary.get_hours(name="Bob", hours=None, rest_days=2, email=None)
print(f"Работник: {emp2.name}, Часы: {emp2.hours}, Email: {emp2.email}, ЗП: {emp2.salary()}")

emp3 = EmployeeSalary.get_email(name="Camila", hours=35, rest_days=None, email=None)
print(f"Работник: {emp3.name}, Часы: {emp3.hours}, Email: {emp3.email}, ЗП: {emp3.salary()}")

EmployeeSalary.set_hourly_payment(500)
print(f"Новая почасовая оплата: {EmployeeSalary.hourly_payment}")

print(f"Новая ЗП для {emp1.name}: {emp1.salary()}")
print(f"Новая ЗП для {emp2.name}: {emp2.salary()}")
print(f"Новая ЗП для {emp3.name}: {emp3.salary()}")
