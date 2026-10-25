# Lecture 23 - composition: a car HAS an engine, a gearbox and wheels.
# Run:  python lectures/23-oop-composition-and-design/examples/composition_basics.py


class PetrolEngine:
    def __init__(self, horsepower):
        self.horsepower = horsepower

    def start(self):
        return f"petrol engine ({self.horsepower} hp): vroom"


class ElectricMotor:
    def __init__(self, kilowatts):
        self.kilowatts = kilowatts

    def start(self):
        return f"electric motor ({self.kilowatts} kW): hum"


class Manual:
    def shift(self):
        return "driver shifts gears"


class Automatic:
    def shift(self):
        return "gearbox shifts by itself"


class Wheel:
    def __init__(self):
        self.pressure = 2.2  # bar


class Car:
    """A car is composed of parts. It delegates the work to them."""

    def __init__(self, model, engine, gearbox):
        self.model = model
        self.engine = engine  # HAS an engine (any object with start())
        self.gearbox = gearbox  # HAS a gearbox (any object with shift())
        self.wheels = [Wheel() for _ in range(4)]  # HAS four wheels

    def drive(self):
        return f"{self.model}: {self.engine.start()}; {self.gearbox.shift()}"  # delegation

    def lowest_tyre_pressure(self):
        return min(wheel.pressure for wheel in self.wheels)


print("Any combination of parts, with ONE Car class:")
cars = [
    Car("Polo", PetrolEngine(95), Manual()),
    Car("Corolla", PetrolEngine(130), Automatic()),
    Car("Leaf", ElectricMotor(110), Automatic()),
]
for car in cars:
    print(f"  {car.drive()}")

print("\nParts can be replaced while the program runs (inheritance cannot do this):")
polo = cars[0]
polo.engine = ElectricMotor(85)  # a conversion: same car object, new engine object
print(f"  {polo.drive()}")

polo.wheels[2].pressure = 1.6
print(f"\nThe car asks its wheels: lowest tyre pressure = {polo.lowest_tyre_pressure()} bar")

print("\nWith inheritance only, every combination would need its own class:")
engines, gearboxes = ["Petrol", "Electric", "Hybrid"], ["Manual", "Automatic", "CVT"]
classes = [f"{e}{g}Car" for e in engines for g in gearboxes]
print(f"  {len(classes)} classes: {', '.join(classes)}")
print(f"  with composition: 1 Car class + {len(engines)} engines + {len(gearboxes)} gearboxes")

assert polo.drive() == "Polo: electric motor (85 kW): hum; driver shifts gears"
assert polo.lowest_tyre_pressure() == 1.6 and len(classes) == 9
