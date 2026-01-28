def div42by(divideBy):
    try:
        return 42 / divideBy
    except ZeroDivisionError:
        print('Error: cannot divide by zero')

print('divide 42 by?')
divideBy=int(input())

print(str(div42by(divideBy)))
