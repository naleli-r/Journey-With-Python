# Naleli Ramashamole
# Program
# 20 October 2022

from number_utils import*

def integer_digits_to_binary(dec):
    if "-" == dec[0]:
        dec.remove("-")
    dec = to_digits(dec)

    binary = []                            
    returned_tuple = divide_by_two(dec)       
    binary.append(returned_tuple[1])

    while not is_zero(returned_tuple[0]):      
        returned_tuple = divide_by_two(returned_tuple[0])
        binary.append(returned_tuple[1])    

    binary.reverse()                       
    return binary

def fraction_digits_to_binary(dec,max_length=3):
    if "-" == dec[0]:
        dec.remove("-")
    dec = to_digits(dec)
    
    binary = []                                    
    returned_tuplee = multiply_by_two(dec)    
    binary.append(returned_tuplee[1])

    while not is_zero(returned_tuplee[0]):
        returned_tuplee = multiply_by_two(returned_tuplee[0])
        binary.append(returned_tuplee[1])
        if len(binary) == max_length:
            break

    return binary

def for_sign(dec):
    if "-" == dec[0]:
        return "-"
    else:
        return ""

def results(real_dec_num):                                   
    print("The binary equivalent is:")
    sign = for_sign(real_dec_num)

    if "." in real_dec_num:
        if "-" in real_dec_num:
            real_dec_num.remove("-")

        nums_before_dp = to_digits(real_dec_num[:real_dec_num.index(".")])  
        nums_after_dp = to_digits(real_dec_num[real_dec_num.index(".")+1:]) 

        binary_equivalent_for_int = integer_digits_to_binary(nums_before_dp)
        binary_equivalent_for_frac = fraction_digits_to_binary(nums_after_dp)
        return sign + to_string(binary_equivalent_for_int) +"."+ to_string(binary_equivalent_for_frac)
    else:
        binary_equivalent_for_int = integer_digits_to_binary(real_dec_num)
        return sign + to_string(binary_equivalent_for_int)



def main():
    real_dec_num = list(input("Enter a decimal real number:\n")) #makes input a list
    print(results(real_dec_num))
    
if __name__== "__main__":
    main()