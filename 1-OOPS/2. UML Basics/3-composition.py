from typing import Optional

class Engine:
    def __init__(self, engine_type:str, horsepower: int):
        self.horsepower = horsepower
        self.engine_type = engine_type

    def start(self):
        print(f"Engine with {self.horsepower} HP started.")

class Car:
    def __init__(self, name:str, engine_type, Horsepower:int):
        self.name = name
        self.engine = Engine(engine_type, Horsepower)
        self.horsepower = Horsepower

    def start(self):
        if self.engine:
            self.engine.start()
            print(f"{self.name} car started.")
        else:
            print(f"{self.name} car has no engine to start.")

# Example usage
car = Car("Toyota", "V6", 300)
car.start()  # Output: Engine with 300 HP started. Toyota car started.

# del car  # Deleting the Car object
# car.start()  # This will raise an error since the car object is deleted