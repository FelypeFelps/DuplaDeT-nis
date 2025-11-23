saldo = float(1000.00)

while True:
    print('1 - Ver Saldo')
    print('2 - Sacar Valor')
    print('3 - Depositar Valor')
    print('4 - Sair')

    opcao = int(input('Escolha uma opção: '))

    if opcao == 1:
        print('Seu saldo é R${saldo}'.format(saldo=saldo))
    elif opcao == 2:
        valor = float(input('Digite o valor para realizar o saque: '))
        if valor > saldo:
            print('Saldo insufuciente. Seu saldo atual é R${saldo}'.format(
                saldo=saldo))
        else:
            saldo -= valor
            print('Saque realizado com sucesso! Seu saldo atual é R${saldo}'.format(
                saldo=saldo))
    elif opcao == 3:
        valor = float(input('Digite o valor para realizar o depósito: '))
        saldo += valor
        print('Depósito realizado com sucesso! Seu novo saldo é R${saldo}'.format(
            saldo=saldo))
    elif opcao == 4:
        print('Sessão encerrada. Obrigado por usar o nosso sistema!')
        break
