# assignment 13 question 5

def Grade(Marks):
    
    if Marks >= 75:
        print("Distinction")
        
    elif Marks >= 60:
        print("First Class")
        
    elif Marks >=50:
         print("Second Class")
    
    else:
        print("Fail")
        
def main():
    value = int(input("Enter Marks :"))
    Grade(value)
    
if __name__ == "__main__":
    main()                 