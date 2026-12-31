# Arithmetic operators:

a= 20
b= 10
# sum (+)
print(a+b)\
# subtract (-)
print(a-b)
# multiple(*)
print(a*b)
# division (/)
print(a/b)
# modulus/remainder (%) 
print(a%b)

# Assignment operators:

a= 20
b= 10
a= b
print(a)

c=7
c += 3  #increment the value of c by 3
c -= 3  #decrement the value of c by 3
print(c)

# Comparison operators:

d= 5<4     # smaller than 4
print(d)      #false

d=5>4     # greater than 4 or not
print(d)      #true

d= 6!=6  # check the value is not equals to 6 
print(d)      #false

d= 7==7  # check the value is equals to 7 or not
print(d)     #true

# Truth  table
# or
print("True or False:", True or False)
print("True or True:", True or True)
print("False or True:", False or True)
print("False or False:", False or False)
# And
print("True and False:", True and False)
print("True and True:", True and True)
print("False and True:", False and True)
print("False and False:", False and False)
#not 
print(not(True))

#is
a=[40,50,90,80]
b=a
print(a is b)

#in
fruits= ['apple','grape','orange']
print("apple" in fruits)

a=5
b=3
print(a & b)
print(~a)
print(a^b)
print(a<<1)
print(b>>2)
