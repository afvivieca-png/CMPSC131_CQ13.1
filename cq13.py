#Question1

class SavingsAcoount:
    # constructor func
    def __init__(self, account_id: int,
                 balance: float,
                 previous_balance: float,
                 annual_interest_rate: float):
        self.account_id = account_id
        self.balance = balance
        self.previous_balance = previous_balance
        self.annual_interest_rate = annual_interest_rate

    # setters - func
    def set_interest_rate(self, updated_interest_rate):
        self.annual_interest_rate = updated_interest_rate

    # getters - func
    def get_monthly_interest_rate(self):
        return self.annual_interest_rate / 12 / 100

    def get_monthly_interest(self):
        return self.balance * self.get_monthly_interest_rate()

    def get_balance_change_percent(self):
        return ((self.balance - self.previous_balance) / self.previous_balance) * 100

    def withdraw(self, amount: float) -> None:
        if amount > self.balance:
            print("Insufficient funds")
        else:
            self.previous_balance = self.balance
            self.balance = self.balance - amount

    def deposit(self, amount: float) -> None:
        self.previous_balance = self.balance
        self.balance = self.balance + amount

def cq():
    annual_interest_rate = 4.5

    account = SavingsAcoount(1122, 20_000.0, 18_500.0, annual_interest_rate) # contructor
    account_2 = SavingsAcoount(1123, 200_000.0, 180_500.0, annual_interest_rate) # constructor

    annual_interest_rate = 3.5

    account.set_interest_rate(annual_interest_rate)

    account.withdraw(2_500.0)
    account.deposit(3_000.0)


    print(f"Account_id: {account.account_id}")
    print(f"current balance: {account.balance}")
    print(f"monthly interest rate: {account.get_monthly_interest_rate() * 100:.2f}%")
    print(f"monthly interest: {account.get_monthly_interest():.2f}")
    print(f"percentage change: {account.get_balance_change_percent():.2f}%")

if __name__ == "__main__":
    cq()