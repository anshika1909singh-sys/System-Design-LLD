from weatherStation import WeatherStation
from tvDisplay import TVdisplay
from observer import Observer
from mobileDisplay import MobileDisplay

ws = WeatherStation()
tv = TVdisplay()

ws.add_observer(tv)
ws.update(30)

"""
Now if we want to add more display, without changing any code in weather station we can add the station.
We can add the station by making an extra file for it and then using main.py we can add it into observer list,
then we can just use the display.
"""

# Adding Mobile display

mb = MobileDisplay()
ws.add_observer(mb)
ws.update(30)

# Removing observer
ws.remove_observer(tv)
ws.update(40)