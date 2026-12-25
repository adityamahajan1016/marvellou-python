# assignment 11 question 2

def countdigit(No):
    count = 0
    
    while No > 0:
        count = count + 1
        No = No // 10 
    print("Count of digit is :", count)    
    return count
        

def main():
    
    value = int(input("Enter the number :"))
    return countdigit(value)

if __name__ == '__main__':
    main()