# Assigenment 3 Quesiton 6
    
import sys

def main():
    
    value = input("Enter a value :")

    print("Data type : ",type(value))

    print("Memory Address : ",id(value))

    print("Size in Byte : ",sys.getsizeof(value))

if __name__ == '__main__':
    main()
    