numero = int(input("Digite um número inteiro: "))

if numero % 2 == 0:
    print("O número é par")
else:
    print("O número é ímpar")

total_questoes = int(input("Digite a quantidade total de questões: "))
acertos = int(input("Digite a quantidade de questões corretas: "))

if total_questoes <= 0:
    print("A quantidade total de questões deve ser maior que zero.")
elif acertos < 0 or acertos > total_questoes:
    print("A quantidade de acertos deve estar entre 0 e o total de questões.")
else:
    percentual = (acertos / total_questoes) * 100

    if percentual >= 80:
        mensagem = "Parabéns!"
    elif percentual >= 70:
        mensagem = "Você foi bem, mas estude mais."
    elif percentual >= 50:
        mensagem = "Você precisa estudar mais!"
    else:
        mensagem = "Você precisa estudar BEM mais!"

    print(f"Percentual de acertos: {percentual:.2f}% - {mensagem}")

x = float(input("Digite o valor do primeiro lado (x): "))
y = float(input("Digite o valor do segundo lado (y): "))
z = float(input("Digite o valor do terceiro lado (z): "))

if x <= 0 or y <= 0 or z <= 0:
    print("Os lados de um triângulo devem ser maiores que zero.")
elif (x + y > z) and (x + z > y) and (y + z > x):
    print("É possível formar um triângulo com esses valores.")
else:
    print("Não é possível formar um triângulo com esses valores.")