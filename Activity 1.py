try:
    no=int(input("Enter a number: "))
    print("The number being entered is", no)
except ValueError as ex:
    print("Exeption:", ex)