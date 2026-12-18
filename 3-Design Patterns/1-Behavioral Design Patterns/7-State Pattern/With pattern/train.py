from transport_mode import TransportMode

class Train(TransportMode):
    def eta(self):
        print("Train will take 5 mins")

    def direction(self):
        print("Sit on your place")
        