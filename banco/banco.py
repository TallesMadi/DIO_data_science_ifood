def deposit(val: float, balance: int | float) -> float:
    balance += val
    return balance

def loot(val: float, balance: int| float) -> float:
    balance -= val
    return val

count = 0
while True:
    val_balance = 0
    print('Extrato [0]\nDepositar [1]\nSacar [2]\nSair [3]')
    answer = input('Escolha uma opção: ')
    if answer == '0':
        print(f'R${val_balance}')
    elif answer == '1':
        try:
            val = float(input('Digite o valor de deposito: '))
            val_balance = deposit(val, val_balance)
            print(f'Saldo: R${val_balance}')
        except:
            print('Digite um valor numérico!')
    elif answer == '2':
        try:
            val = float(input('Digite o valor de deposito: '))
            if val > 500 and count >= 3:
                print('Você excedeu o limite de saque ou passou da quantidade diária de saques no dia.')
            else:
                count += 1
                val_balance = deposit(val, val_balance)
                print(f'Saldo: R${val_balance}')
        except:
            print('Digite um valor numérico!')
    elif answer == '3':
        print('Encerrando processo...')
        break
    else: 
        print('Digite um valor válido!')


