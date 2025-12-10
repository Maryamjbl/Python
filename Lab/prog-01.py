# Program to swap two numbers without using a third variable.

a = int(input("Enter first number"))
b = int(input("Enter the second number"))
print ("Values of variables before swapping")
print("Value of a =",a)
print("Value of b =",b)
temp = a
a = b
b = temp
print ("Values of variables after swapping")
print("Value of a =",a)
print("Value of b =",b) 