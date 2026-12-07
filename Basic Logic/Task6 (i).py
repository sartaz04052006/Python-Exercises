a = float(input("Enter the first side : "))
b = float(input("Enter the second side : "))
c = float(input("Enter the third side : "))

if a <= 0 or b <= 0 or c <= 0 :
    print("Invalid side length")
elif a + b > c and a + c > b and b + c > a :
    if a == b == c :
        print("Equilateral triangle")
    elif a == b or b == c or a == c :
        print("Isosceles triangle")
    else:
        print("Scalene triangle")
else:
    print("Cannot form a triangle") 
