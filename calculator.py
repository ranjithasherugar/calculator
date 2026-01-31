while True:
    print('==='*20)
    print('''
    1. Addition
    2. Subtraction
    3. Multiplication
    4. Division
    5. Power
    6. Modulus
    7. floor division
    8. Exit''')
    choice=int(input('enter your choice : '))
    if choice==8:
        break
    else:
        op1=int(input('Enter the first operand : '))
        op2=int(input('Enter the second operand : '))
        if choice==1:
            print(op1+op2)
        elif choice==2:
            if op1<op2:
                print('operand 1 must be greater than operand 2')
                op1=int(input('enter operand 1'))
                print(op1-op2)
            else:
                print(op1-op2)
        elif choice==3:
            print(op2*op1)
        elif choice==4:
            if op2==0:
                print('Please enter valid number , This input causes Zero division error')
                op2=int(input('Enter value other than zero'))
                print(op1/op2)
            else:
                print(op1/op2)
        elif choice==5:
            print(op1**op2)
        elif choice==6:
            if op2==0:
                print('Please enter valid number , This input causes Zero division error')
                op2=int(input('Enter value other than zero'))
                print(op1%op2)
            else:
                print(op1%op2)
        elif choice==7:
            if op2==0:
                print('Please enter valid number , This input causes Zero division error')
                op2=int(input('Enter value other than zero'))
                print(op1//op2)
            else:
                print(op1//op2)