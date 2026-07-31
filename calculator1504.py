import math
def input_function():
    n=int(input("enter a number: "))
    return n

def power():
    m=int(input("Enter a number to check power: "))

    res=math.pow(input_function(),m)
    print(res)
def square_root():
    res=math.sqrt(input_function())
    print(res)
def logarithm(n=10):
    res=math.log(input_function())
    print(res)
def sin_():
    res=math.sin(input_function())
    print(res)
def cos_():
    n=input_function()
   
    res=math.cos(n)
    print(res)
def tan_():
    n=input_function()
    res=math.tan(n)
    print(res)
def factorial_():
    n=input_function()
    res=math.factorial(n)
    print(res)
def exit_():
    n=input_function
    print("close calculator")
    
   
while True:
    print("--scientific calculator")
    print("1.power ")
    print("2.sqrt")
    print("3.log")
    print("4.sin")
    print("5.cos")
    print("6.tan")
    print("7.factorial")
    print("8.close calculater")
  
    choice=int(input("enter your option:- "))
  
    
        
    if choice==1:
        power()
    elif choice ==2:
        square_root()
        
    elif choice == 3:
        logarithm()
    elif choice == 4:
        sin_()
    elif choice == 5:
        cos_()
    elif choice == 6:
        tan_()
        
    elif choice ==7:
        factorial_()
    elif choice == 8:
        exit_()
        break
      
  


