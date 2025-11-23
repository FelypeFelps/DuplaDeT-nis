frase = input("Digite uma frase: ")
contador = 0

for letra in frase:
    if letra == 'a' or letra == 'A':
        contador += 1

print(f"A letra 'a' aparece {contador} vezes na frase.")
