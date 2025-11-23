contador = 0

numero = int(input('Digite um número: '))
while numero >= 0:
    contador += 1
    numero = int(input('Digite outro número:'))
else:
    print('Número negativo!')
    print('Você digitou {contador} números positivos.'.format(
        contador=contador))
