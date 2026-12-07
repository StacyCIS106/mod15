class Employee:
    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.pay = pay
        self.email = first + '.' + last + '@company.com'

    def bonus(self, rate):
        b = float(rate) * float(self.pay)
        return b

class Manager(Employee):
    def long_bonus(self):
        return 0.40 *float(self.pay)


empl1 = Employee('Frank', 'Alvino', 60000)
empl2 = Manager('Stacy', 'Rosiles', 80000)

mgr1 = Manager('Alyssa', 'Smith', 90000)
mgr2 = Manager('Jenny', 'Johnson', 100000)

rate = float(input("Enter the bonus rate: "))

print ("\n--- Employee Details ---")
for emp in [empl1, empl2]:
    print(f"Name: {emp.first} {emp.last}")
    print(f"Email: {emp.email}")
    print(f"Pay: ${emp.pay}")
    print(f"Bonus Amount: ${emp.bonus(rate)}")
print("\n--- Manager Details ---")
for mgr in [mgr1, mgr2]:
    print(f"Name: {mgr.first} {mgr.last}")
    print(f"Email: {mgr.email}")
    print(f"Pay: ${mgr.pay}")
    print(f"Bonus Amount: ${mgr.bonus(rate)}")
    print(f"Long-Term Bonus Amount: ${mgr.long_bonus()}")