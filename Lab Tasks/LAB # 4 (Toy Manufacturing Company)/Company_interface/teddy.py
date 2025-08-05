from toy import Toy

class Teddy(Toy):
    def __init__(self, color, size, job):
        super().__init__(color, size, job)

    def make_noise(self):
        print("Growl! I'm a teddy bear.")

    # Teddy-specific actions
    def cuddle(self):
        print("I can cuddle and make you feel warm!")

    def decorate_bed(self):
        print("I make your bed look cute and cozy.")
