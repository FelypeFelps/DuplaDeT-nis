def par_ou_impar(n1):
    if n1 % 2 == 0:
        return "P"
    else:
        return "I"
numero = int(input("Digite um número: "))
resultado = par_ou_impar(numero)
print(f'{resultado}')
