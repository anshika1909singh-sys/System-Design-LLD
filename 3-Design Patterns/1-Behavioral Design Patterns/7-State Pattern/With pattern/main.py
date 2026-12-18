from transport_mode import TransportMode
from transport_service import TransportService
from train import Train
from bike import Bike



train = Train()
train.eta()
train.direction()

# Now in future if we want to add one more mode, we can just create a new mode file and import the transport mode
# No need to change anything in transport mode or transport service

transport = TransportService(Bike())
transport.eta()
transport.direction()