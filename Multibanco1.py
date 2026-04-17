print("\n\nCaixa Multibanco")
saldo=float(input("Indique o seu saldo:\n"))

def levantar(saldo):
    if saldo>=0:
        valor=int(input("Valor que quer levantar:\n"))
        saldo-=valor
        print(f"Levantados {valor}€.\nSaldo atual:{saldo}€.")
    
    else: print("Saldo Insuficiente.\n")
    return saldo

def consultar():
    print(f"Saldo: {saldo}€.")

def adicionar(saldo):
    valor_adicionar=int(input("Indique valor que deseja adicionar:\n"))
    saldo+=valor_adicionar
    print(f"Adicionados {valor_adicionar}€.\nSaldo atual:{saldo}€.\n")
    return saldo

while (True):
    escolha=int(input("\nEscolha uma opção.\n1-Ver Saldo.\n2-Levantar Dinheiro.\n3-Introduzir Dinheiro.\n4-Sair.\n\n"))
    match escolha:
        case 1:
            consultar()
        case 2:
            saldo=levantar(saldo)
        case 3:
            saldo=adicionar(saldo)
        case 4:
            print("Sair.\n\n")
            break
        case _:
            print("Opção Inválida.\n")