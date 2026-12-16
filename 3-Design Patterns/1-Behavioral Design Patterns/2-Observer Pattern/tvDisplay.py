from observer import Observer

class TVdisplay(Observer):
    def update(self, temp):
        print(f"TV temperature updated to {temp}")