"""Executa os oito casos de teste solicitados na atividade."""

from triangulo import classificar_triangulo


CASOS_DE_TESTE = [
    ((5, 5, 8), "Triângulo isósceles"),
    ((7, 10, 10), "Triângulo isósceles"),
    ((3, 4, 5), "Triângulo escaleno"),
    ((5, 6, 7), "Triângulo escaleno"),
    ((3, 3, 3), "Triângulo equilátero"),
    ((8, 8, 8), "Triângulo equilátero"),
    ((1, 2, 3), "Não é um triângulo"),
    ((0, 4, 4), "Não é um triângulo"),
]


for numero, (lados, esperado) in enumerate(CASOS_DE_TESTE, start=1):
    obtido = classificar_triangulo(*lados)
    situacao = "PASSOU" if obtido == esperado else "FALHOU"
    print(
        f"Teste {numero}: lados={lados} | esperado={esperado} | "
        f"obtido={obtido} | {situacao}"
    )
