def deposit(val: float, balance: int | float) -> float:
    balance += val
    return balance

def loot(val: float, balance: int| float) -> float:
    balance -= val
    return val

count = 0
while True:
    balance = 0
    print('Depositar [1]\nSacar [2]\nSair [3]')
    answer = input('Escolha uma opção: ')
    if answer == '1':
        try:
            val = float(input('Digite o valor de deposito: '))
            balance = deposit(val, balance)
            print(f'Saldo: R${balance}')
        except:
            print('Digite um valor numérico!')
    elif answer == '2':
        try:
            val = float(input('Digite o valor de deposito: '))
            if val > 500 and count >= 3:
                print('Você excedeu o limite de saque ou passou da quantidade diária de saques no dia.')
            else:
                count += 1
                balance = deposit(val, balance)
                print(f'Saldo: R${balance}')
        except:
            print('Digite um valor numérico!')
    elif answer == '3':
        print('Encerrando processo...')
        break
    else: 
        print('Digite um valor válido!')


