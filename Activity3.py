valid = False
while not valid:
    try:
        n = int(input("Enter a number: "))
        while n%2==0:
            print("Bye")
            break
    except ValueError:
        print("Only enter integer values.")