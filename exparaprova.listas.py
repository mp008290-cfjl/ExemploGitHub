# Faça um algoritmo que solicite 11 valores para o usuário e salve-os em um vetor. Depois de solicitar todos os valores, apresente-os na tela. Entre cada linha apresentada, inclua um separador (por exemplo, "----------------").
print("programa para mostrar os 11 valores que você solicitou")
print()

valores = [0] * 11

for i in range(len(valores)):
    valores[i] = int(input(f"informe o {i + 1}°: "))
    
for i in range(len(valores)):

    print()
    print(f"{valores[i]}")
    print("--------------------")

# Faça um algoritmo que receba 18 números inteiros informados pelo usuário em um vetor. Em seguida, exiba-os em ordem inversa à ordem de entrada
print("programa para mostrar os 18 valores que você solicitou")
print()

valores = [0] * 18


for i in range(len(valores)):
    valores[i] = int(input(f"informe o {i + 1}°: "))
    
for i in range(len(valores)):

    print()
    print(f"{valores[i]}")
    print("--------------------")

# Faça um algoritmo que solicite 12 números inteiros para o usuário. Em seguida, apresente na tela os números pares e, em seguida, os números ímpares.

print("programa que informa o os números ímpares e pares")

numeros = []

for i in range(12):
    numero = int(input(f"Digite o {i + 1}º número inteiro: "))
    numeros.append(numero)

print("\nNúmeros pares:")
for numero in numeros:
    if numero % 2 == 0:
        print(numero)

print("\nNúmeros ímpares:")
for numero in numeros:
    if numero % 2 != 0:
        print(numero)

# Faça um algoritmo que leia o nome e a idade de 7 pessoas. Em seguida, apresente uma lista com os nomes das pessoas que possuem 18 anos ou mais.
print("programa para ler o nome e a idade e listar as pessoas com mais de 18 anos")

QTDE = 7
nomes = [""] * QTDE
idades = [0] * QTDE

for i in range(QTDE):
    nomes[i] = str(input(f"informe o nome da pessoa {i + 1}: "))
    idades[i] = int(input(f"informe a idade da pessoa {i + 1}: "))
    print()

print("pessoas maiores de idade")
for i in range(QTDE):
    if idades[i] >= 18:
        print(f"-{nomes[i]}")
# Faça um algoritmo que solicite 10 números inteiros para o usuário e armazene-os em um vetor. Solicite também um outro número inteiro X. Como resultado, conte quantas vezes o número X aparece dentro do vetor com os números informados inicialmente.

print("programa para contar a quantidade de vezes que o x aparece no vetor")

pessoas = []

for i in range(10):
    numeros = int(input(f"Digite o {i + 1}º número inteiro: "))
    numeros.append(numeros)

x = int(input("Digite o número inteiro X: "))

quantidade = numeros.count(x)

print(f"O número {x} aparece {quantidade} vez(es) no vetor.")

# Faça um algoritmo que solicite 8 valores inteiros e salve-os em um vetor X. Em seguida, solicite mais 8 valores inteiros e salve-os em um outro vetor Y. Apresente na tela, como resultado, cada um dos valores de X multiplicados pelo valor existente na mesma posição em Y.
vetor_x = []
vetor_y = []


print("programa para multiplicar os valores de dois vetores informados pelo usuário")
print()

print("Digite os 8 valores do vetor X:")
for i in range(8):
    valor = int(input(f"X[{i}]: "))
    vetor_x.append(valor)
    print("\nDigite os 8 valores do vetor Y:")
for i in range(8):
    valor = int(input(f"Y[{i}]: "))
    vetor_y.append(valor)

    print("\nResultados das multiplicações:")
for i in range(8):
    resultado = vetor_x[i] * vetor_y[i]
    print(f"X[{i}] x Y[{i}] = {resultado}")

# Faça um algoritmo que leia o nome de 5 alunos e suas notas, armazenando estes dados em um vetor. Em seguida, apresente a média das notas destes alunos e também liste o nome dos alunos cuja nota é menor que 7.
alunos = []

print("programa que mostra a nota média dos alunos e os nomes dos alunos com nota inferior a de 7")
print()

for i in range(5):
    nome = input(f"Digite o nome do aluno {i + 1}: ")
    nota = float(input(f"Digite a nota de {nome}: "))
    alunos.append((nome, nota))

media = sum(nota for nome, nota in alunos) / len(alunos)


print(f"\nMédia das notas: {media:.2f}")
print("Alunos com nota menor que 7:")

for nome, nota in alunos:
    if nota < 7:
        print(nome)

# Solicite 10 números inteiros para o usuário e armazene-os em um vetor. Em seguida, apresente:O resultado da soma dos valores existentes nas posições ímpares;O resultado da multiplicação dos valores existentes nas posições pares.

numeros = []

print("programa para listar e enumerar a quantidade de números pares e ímpares")

for i in range(10):
    numero = int(input(f"Digite o {i + 1}º número inteiro: "))
    numeros.append(numero)

soma_impares = 0
multiplicacao_pares = 1



for posicao, numero in enumerate(numeros, start=1):
    if posicao % 2 == 1:
        soma_impares += numero
    else:
        multiplicacao_pares *= numero

print(f"\nSoma dos valores nas posições ímpares: {soma_impares}")
print(f"Multiplicação dos valores nas posições pares: {multiplicacao_pares}")

#Crie um algoritmo que solicite um número inteiro X. Depois, solicite 32 números inteiros e armazene-os em um vetor. Feito isso, apresente quantas vezes o número “X” apareceu entre os números armazenados no vetor.

x = int(input("Digite o número inteiro X: "))
numeros = []

for i in range(32):
    numero = int(input(f"Digite o {i + 1}º número inteiro: "))
    numeros.append(numero)

    quantidade = numeros.count(x)

print(f"\nO número {x} apareceu {quantidade} vez(es).")

# Faça um algoritmo que solicite 21 números inteiros e armazene-os em um vetor. Caso todos sejam pares, exiba a mensagem “Todos são pares.”; caso exista algum número ímpar, exiba a mensagem “Existem números ímpares” e também quais foram os números ímpares encontrados. Apresente os números ímpares encontrados ordenando-os em ordem crescente.

numeros = []

for i in range(21):
    numero = int(input(f"Digite o {i + 1}º número inteiro: "))
    numeros.append(numero)

impares = sorted(numero for numero in numeros if numero % 2 != 0)

if len(impares) == 0:
    print("Todos são pares.")
else:
    print("Existem números ímpares")
    print("Números ímpares em ordem crescente:", impares)

# Faça um algoritmo que solicite 10 valores e armazene-os em um vetor. Em seguida, solicite 12 valores e armazene-os em um segundo vetor. Por fim, apresente na tela os valores que são comuns a ambos os vetores, ou seja, a lista com os valores que existem tanto no primeiro vetor quanto no segundo. Apresente esta lista ordenada em ordem decrescente.

vetor1 = []
vetor2 = []

print("Digite 10 valores para o primeiro vetor:")
for i in range(10):
    valor = int(input(f"Valor {i + 1}: "))
    vetor1.append(valor)

print("\nDigite 12 valores para o segundo vetor:")
for i in range(12):
    valor = int(input(f"Valor {i + 1}: "))
    vetor2.append(valor)

valores_comuns = sorted(set(vetor1) & set(vetor2), reverse=True)

print("\nValores comuns em ordem decrescente:", valores_comuns)

# Faça um algoritmo que leia uma frase e que conte quantas vogais, quantas consoantes e quantos “outros caracteres” existem na frase informada (caracteres acentuados, pontuação, espaços, etc., contam como “outros caracteres”).

frase = input("Digite uma frase: ")

vogais = "aeiouAEIOU"
letras_sem_acento = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"

quantidade_vogais = 0
quantidade_consoantes = 0
quantidade_outros = 0

for caractere in frase:
    if caractere in vogais:
        quantidade_vogais += 1
    elif caractere in letras_sem_acento:
        quantidade_consoantes += 1
    else:
        quantidade_outros += 1

print(f"\nVogais: {quantidade_vogais}")
print(f"Consoantes: {quantidade_consoantes}")
print(f"Outros caracteres: {quantidade_outros}")

# Faça um algoritmo que leia uma frase e que substitua qualquer caractere que não seja uma vogal ou uma consoante sem acentos por um - (traço). Ex: para a frase "Mais vale um pássaro na mão do que dois voando!", o retorno deve ser "Mais-vale-um-p-ssaro-na-m-o-do-que-dois-voando-"

print("programa permitidor de palavras aceitas")

frase = input("Digite uma frase: ")

letras_validas = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
resultado = ""

for caractere in frase:
    if caractere in letras_validas:
        resultado += caractere
    else:
        resultado += "-"


print("\nResultado:", resultado)

# Crie um algoritmo que leia 12 caracteres e os salve em um vetor. Na sequencia, troque os valores de posição, de forma que o valor existente na posição 1 vá para a posição 0, e o valor existente na posição 0 vá para a posição 1; faça o mesmo para as posições 2 e 3, 4 e 5, e todas as demais. Ao final, apresente o resultado. Ex: Se o usuário informar os valores A, B, C, D, E, F, G, H, I, J, o algoritmo deve retornar os valores B, A, D, C, F, E, H, G, J, I.
caracteres = []

print("programa para embaralhar as letras que você digitar")

for i in range(12):
    while True:
        caractere = input(f"Digite o {i + 1}º caractere: ")
        if len(caractere) == 1:
            caracteres.append(caractere)
            break
        print("Digite apenas um caractere.")

for i in range(0, 12, 2):
    caracteres[i], caracteres[i + 1] = caracteres[i + 1], caracteres[i]

print("\nCaracteres após as trocas:")
print(", ".join(caracteres))

# Faça um algoritmo que leia uma frase e um separador. Na sequencia, apresente a frase informada, mas incluindo aquilo que foi informado como separador entre cada um dos caracteres da frase. Ex: se a frase informada foi "Esta é uma frase de exemplo" e o separador foi "+", o resultado deve ser "E+s+t+a+ +é+ +u+m+a+ +f+r+a+s+e+ +d+e+ +e+x+e+m+p+l+o"

# Leitura dos dados
frase = input("Digite uma frase: ")
separador = input("Digite um separador: ")

# Converte a frase em uma lista de caracteres
lista_caracteres = list(frase)

# Junta os elementos da lista colocando o separador entre eles
resultado = separador.join(lista_caracteres)

print("Resultado:", resultado)