try:
    num1,num2= eval(input("Please enter two numbers: "))
    x = num1/num2
    print(x)
except ZeroDivisionError :
    print("Divison by zero is Error !! ")
except ValueError :
    print("ValueError has occured.")
except SyntaxError :
    print("Comma is missing or format is incorrect.")
except NameError:
    print("NameError has occured.")
finally:
    print("This will execute no matter what.")
