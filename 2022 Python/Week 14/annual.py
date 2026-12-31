# Naleli Ramashamole
# 16 September 2022
# Program about rainfall

def enter_rain():   
    city_name = input("Enter the city name:\n")
    city_name = city_name.lower()
    city_name = city_name.replace(" ","")

    while True:
        try:
            year = int(input("Enter the year:\n"))
        except ValueError:
            print("Sorry, that's not a valid value.")
            continue
        else:
            break
    
    f = open(city_name+"_"+str(year)+".dat","w")

    month_no = 1
    while month_no <= 12:

        try:
            amount_of_rainfall = float(input("Enter a value for month number "+str(month_no)+":\n"))
            f.write(str(amount_of_rainfall)+"\n")
            month_no += 1
        except ValueError:
            print("Sorry, that's not a valid value.")
            continue
    f.close()

    print("Wrote '"+city_name.lower()+"_"+str(year)+".dat'.")
    return 


def read_rain():
    city_name = input("Enter the city name:\n") 
    city_name = city_name.lower()
    city_name = city_name.replace(" ","")
    while True:
        try:
            year = int(input("Enter the year:\n"))
        except ValueError:
            print("Sorry, that's not a valid value.")
            continue
        else:
            break
        
    try:
        invalid = []
        valid = []

        print("Reading '"+city_name+"_"+str(year)+".dat'...")
        f = open(city_name+"_"+str(year)+".dat","r")
        
        counter = 0
        while counter <= 11:
            value = f.readline()
            try:
                value = float(value)
                valid.append(value)
            except:
                invalid.append(value)
                print("Data for month",counter,"is invalid: '"+value[:-1]+"'.")
            counter += 1

        len_valid = len(valid)
        len_invalid = len(invalid)
        
        if len_valid > 0 and len_invalid > 0:
            average = sum(valid_)/len_valid
            print("Invalid values: "+str(len_invalid)+".")
            print("Valid values: "+str(len_valid)+".")
            print("Average of valid values: {:.2f}".format(average)+".")

        elif len_valid == 0 and len_valid > 0:
            print("Invalid values: "+str(len_valid)+".")
            print("Valid values: "+str(len_valid)+".")

        elif len_valid > 0 and len_invalid == 0:
            average = sum(valid)/len_valid
            print("Invalid values: "+str(len_invalid)+".")
            print("Valid values: "+str(len_valid)+".")
            print("Average of valid values: {:.2f}".format(average)+".")

    except IOError:
        print("Sorry, file not found.")



def main():

    while True:
        print("1. Enter rainfall.")
        print("2. Read rainfall.")
        print("3. Quit.")
        option = input("Select an option:\n")

        if option == "1":
            enter_rain()
            continue
        elif option == "2":
            read_rain()
        elif option == "3":
            print("Okay, bye.")
            break
        else:
            print("Invalid option.")


if __name__=='__main__':
    main()
