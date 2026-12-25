# assignment 12 question 3

def Arithmatic(No1,No2):
    print("Addition:",No1 + No2)
    print("Substraction:",No1 - No2)
    print("Multiplication:",No1 * No2)
    print("Division:",No1 % No2)
 
    
def main():
    value1 = int(input("enter the First Number :"))
    value2 = int(input("enter the Second Number :"))
    
    Arithmatic(value1,value2)

if __name__ == '__main__':
    main()
    