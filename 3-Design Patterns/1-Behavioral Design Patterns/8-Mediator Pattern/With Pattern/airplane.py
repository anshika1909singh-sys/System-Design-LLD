from abc import ABC, abstractmethod
from typing import List

class AirTrafficControl(ABC):
    @abstractmethod
    def register_plane(self):
        pass

    @abstractmethod
    def send_message(self):
        pass

class ControlTower(AirTrafficControl):
    def __init__(self):
        self.__airplanes: List[Airplane] = []

    def register_plane(self, new_airplane: Airplane):
        self.__airplanes.append(new_airplane)

    def send_message(self, message, sender):
        for airplane in self.__airplanes:
            if airplane != sender:
                airplane.receive_message(message, sender)

class Airplane:
    def __init__(self, flight_number: str, tower: ControlTower):
        self.__flight_number = flight_number
        self.__tower = tower

        self.__tower.register_plane(self)

    def send_messagee(self, message):
        self.__tower.send_message(message, self)

    def get_flight_number(self):
        return self.__flight_number

    def receive_message(self, message, sender):
        print(f"{self.__flight_number} got {message} from {sender.get_flight_number()}")


control_tower = ControlTower()
air_india = Airplane("AIR-546", control_tower)
indigo = Airplane("IND-123", control_tower)
spice_jet = Airplane("SPICE-123", control_tower)

air_india.send_messagee("I am landing on runway")

# Now if we want add one more flight to send message we can directly add it here without changing the main code
express = Airplane("EXP-123", control_tower)
express.send_messagee("I am on the way to runway")

