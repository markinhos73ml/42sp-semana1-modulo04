import pytest
from operation import Operation


def test_create_credit_operation():
    op = Operation(12345, "Depósito")
    assert op.cents == 12345
    assert op.operation_type.value == "credit"
    assert op.description == "Depósito"


def test_create_debit_operation():
    op = Operation(-5000, "Pagamento de conta")
    assert op.cents == -5000
    assert op.operation_type.value == "debit"
    assert op.description == "Pagamento de conta"


def test_zero_value_raises_value_error():
    with pytest.raises(ValueError):
        Operation(0, "Valor inválido")


def test_repr_contains_all_attributes():
    op = Operation(1000, "Teste")
    repr_str = repr(op)
    assert "Operation(" in repr_str
    assert "cents=1000" in repr_str
    assert "description='Teste'" in repr_str
    assert "OperationType.CREDIT" in repr_str