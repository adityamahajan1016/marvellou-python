# assignment 13 question 2

def AreaCircle(radius):
    PI = 3.14
    Area = PI * radius * radius
    return Area

def main():
    value = int(input("Enter radius :"))
    
    ans = AreaCircle(value)
    print("Area of Circle is :", ans)
    
if __name__ == "__main__":
    main( )    