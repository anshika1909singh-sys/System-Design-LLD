class Airplane:
    def __init__(self, flight_number: str):
        self.__flight_number = flight_number

    def send_messaage(self, message, airplane:Airplane):
        print(f"{self.__flight_number} is sending {message} to {airplane.get_flight_number()}")

    def get_flight_number(self):
        return self.__flight_number


spice_jet = Airplane("Spice-1234")
indigo = Airplane("IND-1122")
air_india = Airplane("AIR-123")

spice_jet.send_messaage("Landing on runway", indigo )
spice_jet.send_messaage("Landing on runway", air_india )

# For this we have to write many lines of code for a same message because we have to send it to many objects