from abc import ABC, abstractmethod

class TransportMode(ABC):
    @abstractmethod
    def eta(self, transport_mode: TransportMode):
        pass

    @abstractmethod
    def direction(self, transport_mode: TransportMode):
        pass
                    