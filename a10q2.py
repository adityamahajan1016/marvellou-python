 # assignment 10 question 2
 
def Addition(No):
    i = 1
    add = 0 
    
    while i <= No:
        add = add + i
         
        i = i + 1
        
    print(add)        
        
def main():
    
    value = int(input("Enter the number :"))
    return Addition(value)
        
if __name__ == '__main__':
        main()