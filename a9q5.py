# Assignment 9 question 4

def divisible():
    
    No = int(input("Enter a Number :"))
    
    if No % 3 == 0 and No % 5 == 0:
        print("Divisible by 3 and 5")
    else:
        print("Not Divisible by 3 and 5")    
        
if __name__ == "__main__":
    divisible()        