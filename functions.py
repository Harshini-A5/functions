#function
'''a function is a block of organised,reusable code and that is used to perform a single or multiple tasks
python gives inbuilt functions like print ,and  can make your oun functions also and these are called user defined functions
functions blocks begin with the keyword def followed by the function name and paranthesis(())'''
#functions
'''a=10
b=20
print("the sum is:",a+b)
print("the diff is:",a-b)
print("the product is:",a*b)
print("the interger division is:",a//b)
print("the modulus division:",a%b)
print("the floor division is:",a/b)
print("the power is:",a**b)
'''
'''a=100
b=200
print("the sum is:",a+b)
print("the diff is:",a-b)
print("the product is:",a*b)
print("the interger division is:",a//b)
print("the modulus division:",a%b)
print("the floor division is:",a/b)
print("the power is:",a**b)
'''
'''a=100
b=2
print("the sum is:",a+b)
print("the diff is:",a-b)
print("the product is:",a*b)
print("the interger division is:",a//b)
print("the modulus division:",a%b)
print("the floor division is:",a/b)
#print("the power is:",a**b)
'''
'''def calculate(a,b):#a,b are arguments
    print("the sum is:",a+b)
    print("the diff is:",a-b)   
    print("the product is:",a*b)
    print("the interger division is:",a//b)
    print("the modulus division:",a%b)
    print("the floor division is:",a/b)
    print("the power is:",a**b)
calculate(10,20)#10,20-positional arguments
calculate(100,200)
calculate(1000,2)'''

'''def add(a,b):
    print(a+b)
add(6,7)'''

'''while(1):
    def add():
        a=int(input("a value:"))
        b=int(input("b value:"))
        print(a+b)
    add()'''
#recursive function
'''def add():
    a=int(input("a value:"))
    b=int(input("b value:"))
    print(a+b)
    add()
add()'''

'''def fullname():
    fname=input("enter fist name:")
    lname=input("enter last name:")
    print((fname+" "+lname).title())
fullname()'''

#return
'''difference between print and return -print just shows the human user output in a console,where return is a keyword which is used to terminate the function and gives back a value from the function'''

'''def cal(a,b):
    return a*b
print(cal(2,3))'''

#print V/s return
'''def cal(a,b):
    c=a+b
    d=a-b
    e=a*b
    print(c)
    print(d)
    print(e)
cal(5,6)'''

'''def cal(a,b):
    c=a+b
    d=a-b
    e=a*b
    return c
    return d
    return e
cal(5,6)'''

'''def cal(a,b):
    c=a+b
    d=a-b
    e=a*b
    return c
    return d
    return e
print(cal(5,6))'''

'''def cal(a,b):
    c=a+b
    d=a-b
    e=a*b
    return c,d,e
print(cal(5,6))'''
