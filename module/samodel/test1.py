def func():
    while True:
        san1= int(input('Первое число: '))
        san2= int(input('Второе число: '))
        op = input('Операция(+-*//%/**: ')
        if op == '+':
            print(san1+san2)
        elif op =='-' :
            print(san1-san2)
        elif op =='*':
            print(san1*san2)
        elif op == '//':
            print(san1//san2)
        elif op == '%':
            print(san1%san2)
        elif op == '/':
            print(san1/san2)
        elif op == '**':
            print(san1**san2)
        else:
            print('Неверная операция')

        while True:
            n = input('Успех. Если хотите продолжить(Yes) или покинуть (No)')
            if n == 'Yes':
                break
            elif n == 'No':
                exit()
            else:
                print('Попробуйте ещё раз:')
                continue

func()




