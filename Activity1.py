try:
  x =  int(input("Please enter a number: "))
  print("The result is ",x)

except ValueError as ex:
    print("ValueError has resulted due to input of",ex)