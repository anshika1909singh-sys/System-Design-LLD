class PhoneDisplay:
    def update(self, new_temp):
        print(f"Phone display temprature = {new_temp}")

class WeatherStation:
    def __init__(self):
        self.__temperature = 0
        self.__phone_display = PhoneDisplay()

    def update(self, new_temp):
        self.__temperature = new_temp
        self.notify_display()

    def notify_display(self):
        self.__phone_display.update(self.__temperature)


ws = WeatherStation()
ws.update(30)


"""
Now if we want add one more display device, we have to change the code in weather station class too,
which is not efficient way to do it, so they are tightly coupled.
To solve this problem, Observer Pattern is used
"""
