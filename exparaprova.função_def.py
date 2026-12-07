# --- em outro arquivo ---
def celsius_para_fahrenheit(celsius):
    return (9 * celsius + 160) / 5
# --- em outro arquivo ---


temp1_c = float(input("Digite a primeira temperatura em °C: "))
temp2_c = float(input("Digite a segunda temperatura em °C: "))

temp1_f = celsius_para_fahrenheit(temp1_c)
temp2_f = celsius_para_fahrenheit(temp2_c)

print(f"{temp1_c} °C equivalem a {temp1_f:.2f} °F")
print(f"{temp2_c} °C equivalem a {temp2_f:.2f} °F")

# --- em outro arquivo ---
def calcular_inverso(numero):
    if numero == 0:
        return None
    return 1 / numero
# --- em outro arquivo ---


numeros = []
for i in range(1, 5):
    valor = float(input(f"Digite o {i}º número: "))
    numeros.append(valor)

for i, valor in enumerate(numeros, start=1):
    inv = calcular_inverso(valor)
    if inv is None:
        print(f"{i}º número ({valor}): não possui inverso (divisão por zero).")
    else:
        print(f"{i}º número ({valor}): inverso = {inv:.4f}")

# --- em outro arquivo ---
def dobro_menos_um(numero):
    return (2 * numero) - 1
# --- em outro arquivo ---


n1 = int(input("Digite o primeiro número inteiro: "))
n2 = int(input("Digite o segundo número inteiro: "))

print(f"Resultado para {n1}: {dobro_menos_um(n1)}")
print(f"Resultado para {n2}: {dobro_menos_um(n2)}")

# --- em outro arquivo ---
def classificar_atleta(idade):
    if idade < 0:
        return "Idade inválida"
    elif idade <= 10:
        return "Infantil"
    elif idade <= 14:
        return "Infantojuvenil"
    elif idade <= 17:
        return "Juvenil"
    else:
        return "Adulto"
# --- em outro arquivo ---


for i in range(1, 4):
    idade = int(input(f"Digite a idade do {i}º atleta: "))
    categoria = classificar_atleta(idade)
    print(f"Atleta {i} -> Categoria: {categoria}")

# --- em outro arquivo ---
def processar_questao_30(valor):
    # Substitua esta lógica pela regra específica da questão 30 da sua lista
    return valor * 2
# --- em outro arquivo ---


entrada = float(input("Informe o valor solicitado na questão 30: "))
resultado = processar_questao_30(entrada)
print(f"Resultado: {resultado}")

# --- em outro arquivo ---
import math


def calcular_temp_cafe(temp_cafeteira, temp_ambiente, instante_i):
    return (temp_cafeteira - temp_ambiente) * math.exp(-0.08 * instante_i) + temp_ambiente
# --- em outro arquivo ---


temp_ambiente = float(input("Digite a temperatura ambiente: "))
temp_cafeteira = float(input("Digite a temperatura do café ao sair da cafeteira: "))
instante_i = float(input("Digite o tempo (instante i) que o café ficou parado: "))

temp_cafe = calcular_temp_cafe(temp_cafeteira, temp_ambiente, instante_i)
print(f"Temperatura do café no instante {instante_i}: {temp_cafe:.2f}")

# com arquivos separados


# --- em arquivo separado com o nome funcoes_par.py ---
def eh_par(numero: int) -> bool:
    return numero % 2 == 0
# --- em arquivo separado com o nome funcoes_par.py ---

from funcoes_par import eh_par

numero = int(input("Digite um número inteiro: "))

if eh_par(numero):
    print("O número é par")
else:
    print("O número é ímpar")

# --- em arquivo separado com o nome funcoes_par.py ---
def eh_par(numero: int) -> bool:
    return numero % 2 == 0
# --- em arquivo separado com o nome funcoes_par.py ---

from funcoes_par import eh_par

n1 = int(input("Digite o primeiro número inteiro: "))
n2 = int(input("Digite o segundo número inteiro: "))

n1_par = eh_par(n1)
n2_par = eh_par(n2)

if n1_par and n2_par:
    print("Ambos são pares")
elif not n1_par and not n2_par:
    print("Ambos são ímpares")
else:
    print("Um é par e o outro é ímpar")

# --- em arquivo separado com o nome funcoes_ano.py ---
def eh_bissexto(ano: int) -> bool:
    return (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0)
# --- em arquivo separado com o nome funcoes_ano.py ---

from funcoes_ano import eh_bissexto

ano = int(input("Digite o ano: "))

if eh_bissexto(ano):
    print(f"O ano {ano} é bissexto")
else:
    print(f"O ano {ano} não é bissexto")

# --- em arquivo separado com o nome funcoes_ano.py ---
def eh_bissexto(ano: int) -> bool:
    return (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0)
# --- em arquivo separado com o nome funcoes_ano.py ---

from funcoes_ano import eh_bissexto


def numero_de_dias(mes: int, ano: int) -> int:
    if mes in (1, 3, 5, 7, 8, 10, 12):
        return 31
    elif mes in (4, 6, 9, 11):
        return 30
    elif mes == 2:
        return 29 if eh_bissexto(ano) else 28
    else:
        return -1


ano = int(input("Digite o ano: "))
mes = int(input("Digite o mês (1 a 12): "))

dias = numero_de_dias(mes, ano)

if dias == -1:
    print("Mês inválido. Informe um valor entre 1 e 12.")
else:
    print(f"O mês {mes}/{ano} possui {dias} dias.")

