# assignment 12 question 5

def reverse(No):
    for i in range(No,0,-1):
        print( i, end = " ")
        
def main():
    value = int(input("Enter the Number :"))
    reverse(value)
    
if __name__ == "__main__":
    main()            