# assignment 11 question 3

def sumdigit(No):
    sum = 0
    
    while No > 0:
        digit = No % 10 
        sum = sum  + digit 
        No = No // 10 
        
        return sum
        

def main():
    
    No = int(input("Enter the number :"))
    ans = sumdigit( No)
    print("Sum of digit is :", ans)
    

if __name__ == '__main__':
    main()