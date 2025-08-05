from Company_interface.bunny import Bunny

class BankManager(Bunny):
    def __init__(self, size):
        super().__init__("Black", size, "Bank Manager")

    def count_money(self):
        print("Bank Manager is counting the cash in the bank")

    def approve_loan(self):
        print("Bank Manager is approving the loan for the customer")