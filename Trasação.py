conta = 1

while conta <= 5:
    print(f"Conta {conta}:")
    saldo = 0
    transacao = 1

    while transacao <= 3:
        valor = float(input(f"Digite o valor da transação {transacao}: "))
        saldo += valor
        transacao += 1

    print(f"Saldo final da conta {conta}: R$ {saldo:.2f}")
    conta += 1

print("Sessão encerrada")
