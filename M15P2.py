class Car:
    def __init__(self, make, model, sticker_price):
        self.make = make
        self.model = model
        self.sticker_price = sticker_price

    def get_make(self):
        return self.make

    def get_model(self):
        return self.model

    def get_sticker_price(self):
        return self.sticker_price
    def discounted_price(self):
        return 0.90 * self.sticker_price

class SportsCar(Car):
    def __init__(self, make, model, sticker_price):
        super().__init__(make, model, sticker_price)
        self.wheels = 'N'
        self.engine = 'N'
        self.interior = 'N'
    def SportWheels(self, choice):
        self.wheels = choice.upper()
    def SportEngine(self, choice):
        self.engine = choice.upper()
    def SportInterior(self, choice):
        self.interior = choice.upper()
    def updated_price(self):
        price = self.sticker_price
        if self.wheels == 'Y':
            price += 1000
        if self.engine == 'Y':
            price += 3000
        if self.interior == 'Y':
            price += 2000
        return price

car1 = Car('Toyota', 'Camry', 28000)
car2 = Car('Honda', 'Civic', 35000)

print("---Standard Car Details---")
for car in [car1, car2]:
    print(f"Make: {car.get_make()}")
    print(f"Model: {car.get_model()}")
    print(f"Sticker Price: ${car.get_sticker_price()}")
    print(f"Discounted Price: ${car.discounted_price()}")

    sport1 = SportsCar('Ford', 'Mustang', 40000)
    sport2 = SportsCar('Chevrolet', 'Camaro', 65000)

combinations = [
    ('N', 'N', 'N'),
    ('Y', 'N', 'N'),
    ('N', 'Y', 'N'),
    ('N', 'N', 'Y'),
    ('Y', 'Y', 'N'),
    ('Y', 'N', 'Y'),
    ('N', 'Y', 'Y'),
    ('Y', 'Y', 'Y')
]

print("\n---Sports Car Details---")
for i, (wheels, engine, interior) in enumerate(combinations):
    sport1.SportWheels(wheels)
    sport1.SportEngine(engine)
    sport1.SportInterior(interior)
    print(f"\nCombination {i + 1}: Wheels: {wheels}, Engine: {engine}, Interior: {interior}")
    print(f"Make: {sport1.get_make()}")
    print(f"Model: {sport1.get_model()}")
    print(f"Sticker Price: ${sport1.get_sticker_price()}")
    print(f"Updated Price: ${sport1.updated_price()}")