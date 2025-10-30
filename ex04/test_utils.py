import pytest
from utils import format_cents

def test_valor_positivo() -> None:
    assert format_cents(11_222_00) == "[+] R$ 11.222,00"
    
def test_valor_negativo() -> None:
    assert format_cents(-1_222_00) == "[-] R$ 1.222,00"
    
