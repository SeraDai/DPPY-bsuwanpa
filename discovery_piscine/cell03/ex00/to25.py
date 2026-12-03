i = int(input("enter a number less than 25: "))
if i > 25:
    print("Error")
else:

 while i < 26:
  print("Inside the loop, my variable is {i}".format(i=i))
  if i == 25:
    break
  i += 1
