from typing import List, Tuple


class InsufficientBalance(Exception):
    """Exceção lançada quando o saldo é insuficiente para realizar uma operação."""

    pass


class Account:
    def __init__(self, account_id: int, cpf: str):
        self.account_id = account_id
        self.cpf = cpf
        self.__balance = 0
        self.__operations: List[Tuple[int, str]] = []

    def deposit(self, amount: int, description: str) -> None:
        if amount <= 0:
            raise ValueError("valor deve ser > 0")
        self.__balance += amount
        self.__operations.append((amount, description))

    def withdraw(self, amount: int, description: str) -> None:
        if amount <= 0:
            raise ValueError("valor deve ser > 0")
        if amount > self.__balance:
            raise InsufficientBalance("saldo insuficiente")
        self.__balance -= amount
        self.__operations.append((-amount, description))

    def statement(self) -> None:
        for amount, description in self.__operations:
            signal = "[+]" if amount > 0 else "[-]"
            print(
                f"{signal} R$ {abs(amount) / 100:,.2f} ({description})".replace(
                    ",", "X"
                )
                .replace(".", ",")
                .replace("X", ".")
                .replace("'", "")
            )
        print(
            f"Balance: {['+' if self.__balance >= 0 else '-']} R$ {abs(self.__balance) / 100:,.2f}".replace(
                ",", "X"
            )
            .replace(".", ",")
            .replace("X", ".")
            .replace("'", "")
        )

    def __str__(self) -> str:
        return (
            f"Account: {self.account_id}\nBalance: [+] R$ {self.__balance / 100:,.2f}".replace(
                ",", "X"
            )
            .replace(".", ",")
            .replace("X", ".")
        )

    def __repr__(self) -> str:
        return f"Account({self.account_id}, '{self.cpf}')"
