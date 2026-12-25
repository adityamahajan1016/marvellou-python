# assignment 13 question 1

def AreaRectangle(Length, Width):
    Area = Length * Width
    return Area

def main():
    value1 = int(input("Enter Length :"))
    value2 = int(input("Enter Width :"))
    
    ans = AreaRectangle(value1,value2)
    print("Area of Rectangle is :", ans)
    
if __name__ == "__main__":
    main( )    