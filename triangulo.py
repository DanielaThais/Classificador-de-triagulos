"""Classifica um triângulo a partir das medidas de seus três lados."""


def classificar_triangulo(lado_a: int, lado_b: int, lado_c: int) -> str:
    """Retorna a classificação do triângulo ou informa que ele é inválido."""
    lados = (lado_a, lado_b, lado_c)

    if any(lado <= 0 for lado in lados):
        return "Não é um triângulo"

    a, b, c = sorted(lados)
    if a + b <= c:
        return "Não é um triângulo"

    if a == b == c:
        return "Triângulo equilátero"
    if a == b or b == c:
        return "Triângulo isósceles"
    return "Triângulo escaleno"


def main() -> None:
    print("Classificador de triângulos")
    try:
        lado_a = int(input("Digite o primeiro lado: "))
        lado_b = int(input("Digite o segundo lado: "))
        lado_c = int(input("Digite o terceiro lado: "))
    except ValueError:
        print("Entrada inválida: digite somente números inteiros.")
        return

    print(classificar_triangulo(lado_a, lado_b, lado_c))


if __name__ == "__main__":
    main()
