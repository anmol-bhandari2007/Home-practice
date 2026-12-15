a= float(input("enter a first no."))
b= float(input("enter a second no."))

op= input("enter a operator(+,-,*,/,%,**:\n")

if op== '+':
    print(a+b)

elif op== '-':
    print(a-b)
elif op== '*':
    print(a*b)
elif op== '/':
    print(a/b)
elif op== '%':
    print(a%b)
elif op== '**':
    print(a**b)
else:
    print("Invalid operation")

