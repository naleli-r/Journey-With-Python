num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

if num2 != 0:
    addition = num1+num2
    subtraction = num1-num2
    multiplication = num1*num2
    division = num1 / num2

    floor_division = num1//num2
    modulus = num1%num2

    #results to be displayed in a formatted table
    data = [["Addition", "+", addition], ["Subtraction", "-", subtraction], ["Multiplication", "*", multiplication], ["Division", "/", division], ["Floor Division", "//", floor_division], ["Modulus", "%", modulus]]
    heading = ["Operation", "Symbol", "Result"]

    print(f"Numbers used were {num1} and {num2}")
    print(f"{heading[0]:<15} {heading[1]:<7} {heading[2]:<12}") #left-aligned texts with character widths for each heading8
    print("-" * 32)
    for Operation, Symbol, Result in data:
        print(f"{Operation:<15} {Symbol:<7} {round(Result, 2):<12}")
else:
    print("Friendly Error: Please enter a non-zero value for the second number as zero is not allowed.")

#would've if it didn't ask for a formatting table
    #print(f"Four Basic Artithmetic Operators:")
    #print(f"Addition: {round(addition,2)} \nSubtraction: {round(subtraction,2)} \nMultiplication: {round(multiplication,2)} \nDivision: {round(division,2)}")
    #print(f"Two Advanced Operations")
    #print(f"Floor Division: {round(floor_division,2)} \nModulus: {round(modulus,2)}")