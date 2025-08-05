from Company_interface.teddy import Teddy

class EngineDriver(Teddy):
    def __init__(self, size):
        super().__init__("Blue", size, "Engine Driver")

    def check_engine(self):
        print("Engine Driver is checking the engine, which is working properly")

    def blown_whistle(self):
        print("Engine Driver is blowing the whistle, to clear the track")