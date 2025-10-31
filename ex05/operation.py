from enum import Enum
from utils import format_cents


class OperationType(Enum):
    """Enum que representa o tipo de operação financeira."""

    CREDIT = "credit"
    DEBIT = "debit"

    def __str__(self):
        return self.value


class Operation:
    """
    Representa uma transação financeira simples.

    Atributos:
        cents (int): valor da operação em centavos (ex: 1234 → R$ 12,34)
        operation_type (str): 'credit' se positivo, 'debit' se negativo
        description (str): descrição textual da operação
    """

    def __init__(self, cents: int, description: str):
        # Verifica se o valor é diferente de zero
        if cents == 0:
            raise ValueError("O valor de 'cents' deve ser diferente de zero.")

        # Atribui os atributos principais
        self.cents = cents
        self.description = description

        # Define automaticamente o tipo da operação
        self.operation_type = OperationType.CREDIT if cents > 0 else OperationType.DEBIT

    def __repr__(self) -> str:
        """
        Representação técnica (útil para debug e logs).
        """
        return (
            f"Operation(cents={self.cents}, "
            f"operation_type={self.operation_type!r}, "
            f"description='{self.description}')"
        )

    def __str__(self) -> str:
        """
        Representação amigável para exibição.
        """
        formatted_value = format_cents(self.cents)
        return f"{formatted_value} ({self.description})"
