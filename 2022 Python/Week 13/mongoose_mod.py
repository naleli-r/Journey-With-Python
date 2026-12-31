#Naleli Ramashamole
#Program about the population of mongooses
#2 September 2022

def population(n):
    if n == 1:
        return 2
    elif n == 2:
        return 2
    elif n == 3:
        return 4
    else:
        return 2*((n-1)-1) + 2*((n-1)-2)
    
def main():
    n = int(input("Number:"))
    print(population(n))
if __name__=='__main__':
    main()