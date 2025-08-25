def eh_bissexto(ano):
    return (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0)

def contar_bissextos(ano_inicial, ano_final):
    if ano_inicial < 2000 or ano_final > 4000 or ano_inicial > ano_final:
        raise ValueError("Intervalo inválido! O ano inicial deve ser >= 2000 e o ano final <= 4000.")
    return sum(1 for ano in range(ano_inicial, ano_final + 1) if eh_bissexto(ano))

if __name__ == "__main__":
    try:
        inicio = int(input("Informe o ano inicial (>=2000): "))
        fim = int(input("Informe o ano final (<=4000): "))
        qtd_bissextos = contar_bissextos(inicio, fim)
        print(f"Quantidade de anos bissextos entre {inicio} e {fim}: {qtd_bissextos}")
    except ValueError as e:
        print(e)
