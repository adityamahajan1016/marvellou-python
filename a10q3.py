 # assignment 10 question 3
 
def Factorial(No):
    i = 1
    fact = 1 
    
    while i <= No:
        fact = fact * i 
        
        i = i + 1
        
    print(fact)        
        
def main():
    
    value = int(input("Enter the number :"))
    return Factorial(value)
        
if __name__ == '__main__':
        main()