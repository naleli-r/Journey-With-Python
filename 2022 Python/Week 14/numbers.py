# Naleli Ramashamole
# Program about numbers
# 16 September 2022

try:
    num_list = []
    filename = input('Enter a filename: ')
    file = open(filename, 'r')


    line = file.readline()
    count = 0
    while len(line) > 0:
        num = int(line)
        num_list.append(num)
        line = file.readline()
        count += 1
    file.close()

    print('Read {} value'.format(count), end='')

    if count is not 1:
        print('s.')
    else:
        print('.')

    index = input("Enter an index (or '[q]uit' to exit): ")
    while not index[0] == 'q':
        index = int(index)
        print('Num at position', index, 'is', num_list[index-1])
        index = input("Enter an index (or '[q]uit' to exit): ")
except ValueError:
    print("Please enter a number or [q] to quit.")
except IndexError:
    print("Out of range, enter numbers from 1 to",len(num_list))
except IOError:
    print("File not found.")


