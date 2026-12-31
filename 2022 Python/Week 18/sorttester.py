# Naleli Ramashamole
# Program about sorting
#9 October 2022

import sortsearch
from time import perf_counter

def main():
    lst_size = int(input("Enter the size of the list: \n"))
    method = input("Choose the sort method: \n1. Selection Sort. \n2. Merge Sort. \n")

    start_time = perf_counter()
    
    lst_1 = sortsearch.generate_number_list(lst_size)
    lst_2 = sortsearch.generate_number_list(lst_size)
    
    if method == "1":  
        print("Before:", lst_1)
        print("After:", sortsearch.selection_sort(lst_1))
    elif method == "2":
        print("Before:", lst_1)
        print("After:", sortsearch.merge_sort(lst_2))
    
    end_time = perf_counter()
    time_taken = end_time - start_time
    print("Time:", time_taken)
main()