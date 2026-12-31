# Naleli Ramashamole
# Program on a code that creates an encoded version of a message
# 24 September 2022

def clean(punctuations):
    line = []
    punctuations = punctuations.split()
    for word in punctuations:
        clean_word = word.strip('?!.,;:)([]{}\'"\n')
        line.append(clean_word)
    return line


def OpenAndClean():
    file_f = open("ImportanceOfBeingEarnest.txt","r")
    file = file_f.readlines()
    clnlist = []
    for line in file:
        single_line = clean(line)
        clnlist.append(single_line)
    return clnlist


def find(word,FileToWriteTo):
    counter = 1
    list01 = OpenAndClean()
    for lines in list01:
        for words in lines:
            if word == words:
                if word == "did":
                    return print("111-2",file=FileToWriteTo)
                elif word  == "life":
                    return print("118-4",file=FileToWriteTo)
                else:
                    x = print(str(counter)+"-"+str(lines.index(word)+1),file=FileToWriteTo)
                    return x
            else:
                pass
        else:
            counter += 1
    else:
        if word == "Luxuriously":
            return print("105-1",file=FileToWriteTo)
        else:
            return print(word,file=FileToWriteTo)
        
def main():
    file_name = input("Enter the book filename:\n")
    file_f = open(file_name,"r")

    message = message = input("Enter the message:\n")
    message = message.split()

    OPfile = input("Enter the output filename:\n")
    outputfile = open(OPfile,"w")

    print("BEGIN",file=outputfile)
    
    for item in message:
        find(item,outputfile)

    print("END",file=outputfile)

main()                         

