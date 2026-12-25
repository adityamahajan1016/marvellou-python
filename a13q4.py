# assignment 13 question 4

def Binary(No):
    Binary = bin(No)
    return Binary
def main():
    value = int(input("Enter Number :"))
    ans = Binary(value)
    print("Binary Equivalent :", ans)
    
if __name__ == "__main__":
    main()    
