class Laptop:
    def __init__(self, processor:str, ram :str, graphic_card :str = None, color: str = None, screen_size: str = None):
        self.processor = processor
        self.ram = ram
        self.graphic_card = graphic_card
        self.color = color
        self.screen_size = screen_size

    def desplay_specs(self):
        print(f"Processor = {self.processor}")
        print(f"Ram = {self.ram}GB")
        if self.graphic_card:
            print(f"Graphic Card = {self.graphic_card}")
        
        