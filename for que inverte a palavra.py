palavra = input('Digite uma palavra: ')
inverso = ''

for letra in palavra:
    inverso = letra + inverso

print('A palavra invertida é:', inverso)


def verificar_senha(senha):

    if len(senha) < 8:
        return "Senha inválida! Deve ter pelo menos 8 caracteres."
    
    if "ifma" not in senha.lower():
        return 'Senha inválida! Deve conter a palavra "ifma".'
    
    return "Senha válida!"

senha_digitada = input("Digite sua senha: ")

resultado = verificar_senha(senha_digitada)
print(resultado)