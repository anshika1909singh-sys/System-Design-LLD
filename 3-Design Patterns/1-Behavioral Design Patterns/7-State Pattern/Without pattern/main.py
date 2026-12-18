from transport import TransportMode, TransportService


transport_service = TransportService(TransportMode.WALKING)
transport_service.eta()
transport_service.directions()

transport_service.set_mode(TransportMode.TRAIN)
transport_service.eta()
transport_service.directions()