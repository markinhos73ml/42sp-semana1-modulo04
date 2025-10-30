from utils import format_cents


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
        self.operation_type = 'credit' if cents > 0 else 'debit'

    def __repr__(self) -> str:
        """
        Representação técnica (útil para debug e logs).
        """
        return f"Operation(cents={self.cents}, description='{self.description}', operation_type='{self.operation_type}')"

    def __str__(self) -> str:
        """
        Representação amigável para exibição.
        """
        formatted_value = format_cents(self.cents)
        return f"{formatted_value} — {self.operation_type.upper()} — {self.description}"
