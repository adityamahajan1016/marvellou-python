# assignment 11 question 1

def chkprime(No):
    
    if No <= 1:
        return False
    
    for i in range (2, No):
        if No % i == 0:   
            return False
        
        return True           

def main():
    
    No = int(input("Enter the number :")) 
    ans = chkprime(No)
    
    if ans == True:
        print("It is prime number")
    else:
        print("It is Not prime number")    

if __name__ == '__main__':
    main()