a = int(input('Enter First Number :- '))
b = int(input('Enter Second Number :- '))
op = input('Input an operator (+, -, *, /, %, ** & //) :-')

if op == '+':
    print(a + b)
elif op == '-':
    print(a - b)
elif op == '*':
    print(a * b)
elif op == '/':
    print(a / b)
elif op == '%':
    print(a % b)
elif op == '**':
    print(a ** b)
elif op == '//':
    print(a // b)
else:
    print("Invalid Operator")