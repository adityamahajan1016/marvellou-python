# assignment 12 question 4
def sequenceDisplay(No):
    for i in range(1, No + 1):
        print(i, end = " ")
    
def main():
    value = int(input("Enter the Number :"))
    return sequenceDisplay(value)
    
if __name__ == '__main__':
    main()
        