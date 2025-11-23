palavra = (input('Digite um palavra: '))
vogais_mi = 'aeiou'
vogais_ma = 'AEIOU'
contador = 0

for letra in palavra:
    if letra in vogais_mi or letra in vogais_ma:
        contador += 1

print(f'A palavra "{palavra}" tem {contador} vogais.')
