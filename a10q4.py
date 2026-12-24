 # assignment 10 question 4
 
def Even(No):
    i = 1 
    
    while i <= No:
        if i % 2 == 0:
            
            print(i)
            
        i = i + 1
        
def main():
    
    value = int(input("Enter the number :"))
    return Even(value)
        
if __name__ == '__main__':
        main()