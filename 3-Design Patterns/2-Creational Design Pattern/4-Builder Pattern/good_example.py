"""
Builder design makes the code more readable by method chaining
"""
class Laptop:
    processor = None
    ram = None
    graphic_card = None
    color = None
    screen_size = None
    
    def display_specs(self):
        if self.processor:
            print(f"Processor = {self.processor}")
        if self.ram:
            print(f"Ram = {self.ram}GB")
        if self.graphic_card:
            print(f"Graphic Card = {self.graphic_card}")
        if self.color:
            print(f"Color = {self.color}")
        if self.screen_size:
            print(f"Screen Sixe = {self.screen_size}")

class LaptopBuilder:
    def __init__(self):
        self.__laptop = Laptop()

    def set_processor(self, processor):
        self.__laptop.processor = processor
        return self
    def set_ram(self, ram):
        self.__laptop.ram = ram
        return self
    def set_graphic_card(self, graphic_card):
        self.__laptop.graphic_card = graphic_card
        return self
    def set_color(self, color):
        self.__laptop.color = color
        return self
    def set_screen_size(self, screen_size):
        self.__laptop.screen_size = screen_size
        return self

    def build(self):
        return self.__laptop

# Method Chaining
laptop1 = LaptopBuilder().set_processor("i5-3232").set_ram("5").build()
laptop1.display_specs()


laptop2 = LaptopBuilder().set_processor("i5-3232").set_ram("5").set_color("Grey").build()
laptop2.display_specs()