from transport_mode import TransportMode

class Bike(TransportMode):
    def eta(self):
        print("Bike will take 15 mins")

    def direction(self):
        print("Go to overfly")