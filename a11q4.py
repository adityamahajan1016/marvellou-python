# assignment 11 question 4

def Reverse(No):
    rev = 0
    
    while No > 0:
        digit = No % 10 
        rev = (rev * 10) + digit  
        No = No // 10 
    if No < 0:
        rev = -rev    
        
    return rev
        

def main():
    
    val = int(input("Enter the number :"))
    ans = Reverse( val)
    print("reverse number :", ans)
    

if __name__ == '__main__':
    main()