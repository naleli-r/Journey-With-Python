#Naleli Ramashamole
#Fixed version of the palindrome code
#4 September 2022

import string

def palindrome(s):
    if len(s) == 1:
        return s.isalpha()
    else:
        no_space = s.replace(' ', '').lower()
        new_s = no_space.translate(str.maketrans('', '', string.punctuation))
        new_sss = ''.join(reversed(new_s)) #example of iteration
        
        if new_s == new_sss:
            return True
        else:
            return False

def main():
    s = input("string:")
    print(palindrome(s))
if __name__=='__main__':
    main()
    