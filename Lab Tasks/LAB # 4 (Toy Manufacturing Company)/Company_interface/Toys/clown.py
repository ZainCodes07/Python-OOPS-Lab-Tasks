from Company_interface.bunny import Bunny

class Clown(Bunny):
    def __init__(self, size):
        super().__init__("White", size, "Clown")

    def juggle(self):
        print("Clown is performing juggling with 5 balls.")

    def perform_tricks(self):
        print("Clown is performing tricks with a magic hat.")