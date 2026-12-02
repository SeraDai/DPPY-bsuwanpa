a = input("enter the first number: ")
y = input("enter the second number: ")
z = ((float(a)) * (float(y)))
print("{a} x {y} = {z}".format(a=a,y=y,z=z))
if (float(z)) == 0:
 print("This number is zero")
elif (float(z)) < 0:
    print("This number is negative")
elif (float(z)) > 0:
    print("This number is positive")