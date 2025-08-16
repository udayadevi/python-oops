#project on inheritance based on vehicle management 
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def start(self):
        print(f"{self.brand} {self.model} is starting")

    def stop(self):
        print(f"{self.brand} {self.model} is stopping")
    def display(self):
        print("-----------------------")


class Car(Vehicle):
    def __init__(self, brand, model):
        super().__init__(brand, model)

    def play_music(self):
        print(f"{self.brand} {self.model} is playing music ")


class Bike(Vehicle):
    def __init__(self, brand, model):
        super().__init__(brand, model)

    def kick_start(self):
        print(f"{self.brand} {self.model} is kick-starting ")


class Truck(Vehicle):
    def __init__(self, brand, model):
        super().__init__(brand, model)

    def load_cargo(self):
        print(f"{self.brand} {self.model} is loading cargo ")


# Create Car object
v = Car("Toyota", "Innova")
v.start()
v.play_music()
v.stop()
v.display()

# Create Bike object
b = Bike("Honda", "Shine")
b.kick_start()
b.start()
b.stop()
b.display()

# Create Truck object
t = Truck("Tata", "Ace")
t.start()
t.load_cargo()
t.stop()
t.display()
