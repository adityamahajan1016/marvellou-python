# assignment 11 question 4

def chkpalindrome(No):
    temp = No
    rev = 0
    
    while No > 0:
        digit = No % 10 
        rev = (rev * 10) + digit  
        No = No // 10 
        
    if temp == rev:
        return True
    else:
        return False

           
def main():
    
    val = int(input("Enter the number :"))
    ans = chkpalindrome( val)
    
    if ans == True:
        print("It is Palindrome")
    else:
        print("It is Not Palindrome")    

if __name__ == '__main__':
    main()