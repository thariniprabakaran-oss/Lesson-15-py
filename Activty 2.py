try:
    n1,n2=eval(input("Enter 2 no's, seperated by a comma: "))
    res=n1/n2
    print("The result is",res)
#Using multiple exept blocks for diffrnt kinds of error

except ZeroDivisionError:
    print("Division by 0 is an error.")
except SyntaxError:
    print("Comma missing. Enter no's in format 1,2.")
except:
    print("Wrong input.")
else:
    print("No exeptions.")
finally:
    print("This code will execute no matter what.")