from toy import Toy

class Bunny(Toy):
    def __init__(self, color, size, job):
        super().__init__(color, size, job)

    def make_noise(self):
        print("Squeak! I'm a bunny rabbit.")

    # Bunny-specific actions
    def hop(self):
        print("I can hop around happily!")

    def wiggle_nose(self):
        print("I wiggle my nose to look adorable!")
