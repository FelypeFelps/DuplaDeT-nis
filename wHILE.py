import random
tentativas = 0

numero_aleatorio = random.randint(1, 100)

while True:
    palpite = int(input('Digite um número: '))
    tentativas += 1
    if palpite == numero_aleatorio:
        print(
            f'Parabéns! O número era {numero_aleatorio} e você acertou com {tentativas} tentativa(s)!')
        break
    elif palpite < numero_aleatorio:
        print('Tente um número maior.')
    else:
        print('Tente um número menor.')
