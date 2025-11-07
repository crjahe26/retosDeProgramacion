#for i in range(1, 101):
#    if (i%3 == 0) & (i%5 == 0):
#        print(f'i es {i} -> "fizzbuzz"')
#    elif (i%3 == 0):
#        print(f'i es {i} -> "fizz"')
#    elif (i%5 == 0):
#        print(f'i es {i} -> "buzz"')
#    else:
#        print(f'i es {i} -> "NA"')

for i in range(1, 101):
    resultado = ""
    if (i%3 == 0):
        resultado += 'fizz'
    if (i%5 == 0):
        resultado += 'buzz'
    print(resultado or i)