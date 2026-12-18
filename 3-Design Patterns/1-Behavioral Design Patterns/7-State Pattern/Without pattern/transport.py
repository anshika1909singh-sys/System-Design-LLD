from enum import Enum


class TransportMode(Enum):
    WALKING = "walking"
    TRAIN = "train"
    BIKE = "bike"

class TransportService:
    def __init__(self, transport_mode:TransportMode):
        self.__transport_mode = transport_mode

    def set_mode(self, new_transport_mode:TransportMode):
        self.__transport_mode = new_transport_mode

    def eta(self):
        if self.__transport_mode == TransportMode.WALKING:
            print("Walking will take 15 mins")
        elif self.__transport_mode == TransportMode.BIKE:
            print("Bike will take 10 mins")
        elif self.__transport_mode == TransportMode.TRAIN:
            print("Train will take 5 mins")

    def directions(self):
        if self.__transport_mode == TransportMode.WALKING:
            print("Go straight and take left")
        elif self.__transport_mode == TransportMode.BIKE:
            print("Go to flyover")
        elif self.__transport_mode == TransportMode.TRAIN:
            print("Just sit in your coach")


"""
Problems - 
1- Many if-else
2- Tight Dependencies
3- If we change a transport mode, we have to modify the transport service and transport mode code
4- Violates Open Closed Principle
"""