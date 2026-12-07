# Refaça a questão 99, mas agora armazenando os dados de cada uma das pessoas em um dicionário ao invés de uma tupla.

pessoas = []

for i in range(1, 11):
    print(f"---pessoa{i}---")
    nome = input("digite o nome: ").strip()
    idade = int(input("Digite a senha: "))

    pessoa = {
        "nome": nome,
        "idade": idade
    }
    pessoas.append(pessoa)

print("\n=== pessoas com menos de 18 anos===")
for pessoa in pessoas:
    if pessoa["idade"] < 18:
        print(f"nome: {pessoa['nome']} | idade: {pessoa['idade']}anos")

    print("\n=== pessoas com 18 anos ou mais===")
    for pessoa in pessoas:
        if pessoa["idade"] >= 18:
            print(f"nome: {pessoa['nome']}anos")

# Crie um algoritmo que carregue os dados existentes no arquivo moedas.csv. Depois, solicite para o usuário um valor em R$ e a moeda de destino. Apresente, como resultado, o nome da moeda e o valor convertido para esta moeda.

import os 

def busca_dados_arquivo():
    dados = {}

    arquivo = open("moedas - moedas.csv", mode="r", encoding="utf8")
    try:
        for linha in arquivo:
            partes = linha.split(",")
            if len(partes) == 3:
                pais = partes[0]
                sigla = partes[1]
                capital = partes[2]
                dados[sigla] = (pais, capital)
    finally: 
        arquivo.close()

    return dados



print("as moedas de cada país e suas conversões")
print()

dados = busca_dados_arquivo()


sigla = input("informe a sigla do país desejado: ").upper()

print()
if sigla in dados:
    print(f"nome do país: {dados[sigla][0]}")
    print(f"capital: {dados[sigla][1]}")
else:
    print("sigla não encontrada")

      