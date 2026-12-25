# assignment 12 question 1

def chkvowel(ch):
    
    if ch =='a' or ch =='e' or ch =='i' or ch =='o' or ch =='u' or ch =='A' or ch =='E'or ch =='I' or ch =='O' or ch =='U' :
        return True
    else:
        return False
    
def main():
    ch = input("enter the character:")
    
    ans = chkvowel(ch)
    
    if ans == True:
        print("Vowel")
    else:
        print("Consonant")        
    


if __name__ == '__main__':
    main()
    