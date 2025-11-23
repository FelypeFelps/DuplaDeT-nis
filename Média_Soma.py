numerador = 0
denominador = 0
numero = float(input('Digite um número (ou 0 para parar): '))

while True:
    numerador += numero
    denominador += 1
    numero = float(input('Digite outro número (ou 0 para parar): '))
    if numero == 0:
        media = float(numerador / denominador)
        break
print('Você digitou {denominador} números'.format(denominador=denominador))
print('A soma dos número que você digitou é {numerador}'.format(numerador=numerador))
print('A média dos números que você digitou é {media}'.format(media=media))