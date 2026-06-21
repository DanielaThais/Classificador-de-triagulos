# Classificador de Triângulos

Programa em Python que verifica se três valores inteiros podem formar um
triângulo e o classifica como equilátero, isósceles ou escaleno.

## Requisitos

- Python 3

## Como executar

No terminal, execute:

```bash
python3 triangulo.py
```

Em seguida, informe as medidas dos três lados quando solicitado.

## Executando os testes

Para executar os oito casos de teste da atividade:

```bash
python3 testar_triangulo.py
```

O arquivo de testes apresenta as entradas, os resultados esperados, os
resultados obtidos e a situação de cada teste.

## Regras consideradas

- Todos os lados devem ser maiores que zero.
- A soma dos dois menores lados deve ser maior que o maior lado.
- Três lados iguais formam um triângulo equilátero.
- Dois lados iguais formam um triângulo isósceles.
- Três lados diferentes formam um triângulo escaleno.
