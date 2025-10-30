import pytest
from operation import Operation

def test_create_credit_operation():
    op = Operation(12345, "Depósito")
    assert op.cents == 12345
    assert op.operation_type == "credit"
    assert op.description == "Depósito"
    assert "CREDIT" in str(op)  # Verifica saída amigável

def test_create_debit_operation():
    op = Operation(-5000, "Pagamento de conta")
    assert op.cents == -5000
    assert op.operation_type == "debit"
    assert op.description == "Pagamento de conta"
    assert "DEBIT" in str(op)

def test_zero_value_raises_value_error():
    with pytest.raises(ValueError):
        Operation(0, "Valor inválido")

def test_repr_contains_all_attributes():
    op = Operation(1000, "Teste")
    repr_str = repr(op)
    assert "Operation(" in repr_str
    assert "cents=1000" in repr_str
    assert "description='Teste'" in repr_str
    assert "operation_type='credit'" in repr_str
