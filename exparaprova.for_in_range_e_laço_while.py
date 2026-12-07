# usando laço while
numero = int(input("Digite um número para ver a tabuada: "))
contador = 1

while contador <= 10:
    resultado = numero * contador
    print(f"{numero} x {contador} = {resultado}")
    contador += 1

soma = 0

for numero in range(1, 10001):
    soma += numero

print(f"Soma total: {soma}")

soma = 0
numero = 1

while numero <= 10000:
    soma += numero
    numero += 1

print(f"Soma total: {soma}")

for numero in range(11, 51, 2):
    print(numero)

numero = 11

while numero <= 50:
    if numero % 2 != 0:
        print(numero)
    numero += 1

numero = 11

while numero <= 50:
    if numero % 2 != 0:
        print(numero)
    numero += 1

numero = 11

while numero <= 50:
    print(numero)
    numero += 2

x = float(input("Digite o valor de x: "))
soma = 0

for expoente in range(1, 31):
    soma += x ** expoente

print(f"Soma dos 30 primeiros termos: {soma}")

soma = 0

while True:
    numero = int(input("Digite um número inteiro (0 para encerrar): "))
    if numero == 0:
        break
    soma += numero

print(f"Soma dos valores informados: {soma}")

pares = 0
impares = 0

while True:
    numero = int(input("Digite um número inteiro (0 para encerrar): "))
    if numero == 0:
        break
    if numero % 2 == 0:
        pares += 1
    else:
        impares += 1

print(f"Quantidade de números pares: {pares}")
print(f"Quantidade de números ímpares: {impares}")

numero = int(input("Digite um número inteiro: "))

if numero < 0:
    print("Números negativos não possuem fatorial.")
else:
    fatorial = 1
    for i in range(1, numero + 1):
        fatorial *= i
    print(f"{numero}! = {fatorial}")

maior = None

while True:
    numero = int(input("Digite um número inteiro (negativo para encerrar): "))
    if numero < 0:
        break
    if maior is None or numero > maior:
        maior = numero

if maior is not None:
    print(f"Maior número informado: {maior}")
else:
    print("Nenhum número positivo ou zero foi informado.")