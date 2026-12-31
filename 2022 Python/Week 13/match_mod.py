#Naleli Ramashamole
#Program about matching words
#4 September 2022

def equals(word_one, word_two):
    if word_one == word_two:
        return True
    else:
        return False
    
def query(pattern, word):
    if len(pattern) == 1 and len(word) == 1: #w
        return True #W    
    elif pattern[0] == word[0] and pattern[-1] == word[-1] and len(pattern) == len(word):
        return True
    else:
        return False

def match(pattern, word):
    if len(pattern) == 1:
        return True
    elif pattern[0] == '*':
        if pattern[1] == '*':
            return False
        elif pattern[-1] == word[-1]:
            return True
    else:
        return True   
    
def main():
    word_one = input("Word one:")
    word_two = input("Word two:")
    print(equals(word_one, word_two))
    
    pattern = input("Pattern:")
    word = input("Word:")
    print(query(pattern, word)) 
    
    pattern = input("Pattern:")
    word = input("Word:")
    print(match(pattern, word))    
if __name__=='__main__':
    main()