numero_digitado = int(input('Digite um númeor inteiro:'))

print(f'A tabuada do {numero_digitado} é:')
for x in range(1, 11):
    resultado = numero_digitado * x
    print(f'{numero_digitado} X {x} = {resultado}')
