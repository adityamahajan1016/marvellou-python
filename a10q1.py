 # assignment 10 question 1
 
def table(No):
    for i in range(1,11):
        mul = No * i 
        
        print(mul)
        
def main():
    
    value = int(input("Enter the number :"))
    return table(value)
        
if __name__ == '__main__':
        main()