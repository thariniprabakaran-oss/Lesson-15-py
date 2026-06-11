val=False
while not val:
    try:
        n=int(input("Enter a number: "))
        while n%2==0:
            print("bye")
        val=True
    except ValueError:
        print("INVALID")