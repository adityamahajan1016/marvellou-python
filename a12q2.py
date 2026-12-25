# assignment 12 question 2

def factor(No):
    
    for i in range (1, No + 1 ):
        if No % i == 0:
            print(i, end = " ")
    
def main():
    value = int(input("enter the Number :"))
    
    ans = factor(value)

if __name__ == '__main__':
    main()
    