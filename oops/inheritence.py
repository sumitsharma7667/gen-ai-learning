'''
## single inheritance
class cars:
    def __init__(self, name, engineType):
        self.name = name
        self.engineType = engineType

    def display(self, modal):
        print(f"Car Name: {self.name}, Engine Type: {self.engineType}")
        print(f"Car Modal: {modal}")

class tesla(cars):
    def __init__(self, name, engineType, batteryCapacity):
        super().__init__(name, engineType)
        self.batteryCapacity = batteryCapacity

    def display(self, modal):
        super().display(modal)
        print(f"Battery Capacity: {self.batteryCapacity} kWh")

teslaObject = tesla("Tesla Model S", "Electric", 100)
teslaObject.display("2013")
'''


## multiple inheritance
class Vehicle:
    def __init__(self, name):
        self.name = name

    def display_name(self):
        print(f"Vehicle Name: {self.name}")

class ElectricVehicle:
    def __init__(self, batteryCapacity):
        self.batteryCapacity = batteryCapacity

    def display_battery(self):
        print(f"Battery Capacity: {self.batteryCapacity} kWh")

class Tesla(Vehicle, ElectricVehicle):
    def __init__(self, name, batteryCapacity):
        Vehicle.__init__(self, name)
        ElectricVehicle.__init__(self, batteryCapacity)

    def display_info(self):
        self.display_name()
        self.display_battery()

teslaObject = Tesla("Tesla Model S", 100)
teslaObject.display_info()