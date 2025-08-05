from Company_interface.teddy import Teddy

class Gardener(Teddy):
    def __init__(self, size):
        super().__init__("Red", size, "Gardener")

    def plant_seeds(self):
        print("Gardener plants seeds of potatoes")

    def trim_bushes(self):
        print("Gardener trim the extra and unwanted bushes from the garden")