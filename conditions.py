a = int(input("Enter the number1 : "))
b = int(input("Enter the number2 : "))
c = int(input("Enter the number3 : "))

if a>b and a>c:
    print("Number 1 is greater")

elif b>a and b>c:
    print("Number 2 is greater")

elif c>a and c>b:
    print("Number 3 is greater")

elif a==b and a!=c:
    print("A and B are equal and greater")

elif a==c and a!=b and b!=c:
    print("A and C are equal and greater" )

elif b==c and b!=a and a!=c:
    print("B and C are equal and greater")

else:
    print("All equal")