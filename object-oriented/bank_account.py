"""Bank account model with guarded deposits and withdrawals."""


class BankAccount:
    def __init__(self, owner: str, balance: float = 0.0) -> None:
        if balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self.owner, self._balance = owner, balance

    @property
    def balance(self) -> float:
        return self._balance

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self._balance += amount

    def withdraw(self, amount: float) -> None:
        if amount <= 0 or amount > self._balance:
            raise ValueError("Invalid amount or insufficient funds.")
        self._balance -= amount


if __name__ == "__main__":
    account = BankAccount("Demo", 100)
    account.deposit(50)
    account.withdraw(25)
    print(account.balance)
