import unittest
from io import StringIO
from contextlib import redirect_stdout

from account import Account, InsufficientBalance


class TestAccount(unittest.TestCase):
    def setUp(self):
        """Cria uma conta nova para cada teste."""
        self.acc = Account(123, "123.456.789-01")

    def test_initial_state(self):
        """Verifica se o estado inicial está correto."""
        self.assertEqual(self.acc.account_id, 123)
        self.assertEqual(self.acc.cpf, "123.456.789-01")
        # Testa __repr__
        self.assertEqual(repr(self.acc), "Account(123, '123.456.789-01')")
        # Testa __str__
        self.assertIn("Account: 123", str(self.acc))
        self.assertIn("R$ 0,00", str(self.acc))

    def test_deposit_valid(self):
        """Depósito válido deve aumentar o saldo."""
        self.acc.deposit(10000, "Depósito inicial")
        output = self._capture_statement()
        self.assertIn("R$ 100,00", output)
        self.assertIn("Balance: [+] R$ 100,00", output)

    def test_deposit_invalid_value(self):
        """Depósito com valor inválido deve lançar exceção."""
        with self.assertRaises(ValueError) as ctx:
            self.acc.deposit(0, "Depósito inválido")
        self.assertEqual(str(ctx.exception), "valor deve ser > 0")

    def test_withdraw_valid(self):
        """Saque válido deve diminuir o saldo."""
        self.acc.deposit(10000, "Depósito inicial")
        self.acc.withdraw(5000, "Saque em caixa")
        output = self._capture_statement()
        self.assertIn("[-] R$ 50,00 (Saque em caixa)", output)
        self.assertIn("Balance: [+] R$ 50,00", output)

    def test_withdraw_insufficient_balance(self):
        """Saque com saldo insuficiente deve lançar exceção."""
        with self.assertRaises(InsufficientBalance) as ctx:
            self.acc.withdraw(10000, "Tentativa de saque")
        self.assertEqual(str(ctx.exception), "saldo insuficiente")

    def test_withdraw_invalid_value(self):
        """Saque com valor inválido deve lançar exceção."""
        with self.assertRaises(ValueError) as ctx:
            self.acc.withdraw(0, "Saque inválido")
        self.assertEqual(str(ctx.exception), "valor deve ser > 0")

    def _capture_statement(self):
        """Captura o texto impresso pelo método statement."""
        f = StringIO()
        with redirect_stdout(f):
            self.acc.statement()
        return f.getvalue().strip()


if __name__ == "__main__":
    unittest.main()
