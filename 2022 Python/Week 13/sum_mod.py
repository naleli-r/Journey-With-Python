# Naleli Ramashamole
# Program to calculate the sum of numbers to n
# 31 August 2022


def sum_to_n(n):
    if n == 0:
        return 0
    else:
        return n+sum_to_n(n-1) #e tlo li kopanya kaofela
    
def main():
    n = int(input("Enter n:"))
    print(sum_to_n(n))
if __name__=='__main__':
    main()