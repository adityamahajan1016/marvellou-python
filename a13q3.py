# assignment 13 question 3

def perfectno(No):
    val = 0
    for i in range(1,No):
        if No % i == 0:
            val = val + i
    if No > 0 and val == No:
        return True
    else:
        return False      

def main():
    value = int(input("Enter Number :"))
    
    ans = perfectno(value)
    
    if ans == True:
        print("it is Perfect Number")
    else:
        print("it is Not Perfect Number")
    
if __name__ == "__main__":
    main( )    