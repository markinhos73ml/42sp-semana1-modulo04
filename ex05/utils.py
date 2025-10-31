def format_cents(valor: int) -> str:
    """
    Converte um valor inteiro (em centavos) para uma string formatada no padrão brasileiro.
    """

    # Determina o sinal e trabalha com o valor absoluto
    sinal = "[+]" if valor >= 0 else "[-]"

    # Formata com separador de milhar e vírgula decimal
    valor_formatado = (
        f"{abs(valor / 100):,.2f}".replace(",", "v").replace(".", ",").replace("v", ".")
    )

    return f"{sinal} R$ {valor_formatado}"
