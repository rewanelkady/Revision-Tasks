def div_number(a,b):
    return a/b

def main ():

    try :
        num1 = float(input("Enter first number : "))
        num2 = float(input("Enter second number : "))
        result = div_number(num1,num2)
        print("Result = " , result)

    except ValueError:
        print("Error! , Value of number isn't number")
    except ZeroDivisionError :
        print("Error! , The second number = 0")


main()