from Company_interface.Toys.engine_driver import EngineDriver
from Company_interface.Toys.gardener import Gardener
from Company_interface.Toys.clown import Clown
from Company_interface.Toys.bank_manager import BankManager

if __name__ == "__main__":

    toy1 = EngineDriver("Small")
    toy1.make_noise()
    toy1.show()
    toy1.check_engine()
    toy1.blown_whistle()
    print()

    toy2 = Gardener("Medium")
    toy2.make_noise()
    toy2.show()
    toy2.plant_seeds()
    toy2.trim_bushes()
    print()

    toy3 = Clown("Large")
    toy3.make_noise()
    toy3.show()
    toy3.juggle()
    toy3.perform_tricks()
    print()

    toy4 = BankManager("Medium")
    toy4.make_noise()
    toy4.show()
    toy4.count_money()
    toy4.approve_loan()
    print()
