km = float(input("Kilometers you want to drive: "))
petrol = float(input("Current petrol price per liter: "))

liters_needed = km/10 #assumtion that their car uses 1l for every 10km driven

total_cost = round(liters_needed*petrol, 2)

print(f"The total cost is R{total_cost}.")

#need to review because the 1l/km thing is getting me
#1. Ask the user how many kilometers they want to drive.
#2. Ask them for the current petrol price per liter (this can be a decimal, like R22.45).#
# 3. Assume their car uses exactly 1 liter of fuel for every 10 kilometers driven.
    #(Formula: liters_needed = kilometers / 10).
#4. Calculate the total cost (liters_needed * petrol_price).
#5. Use type casting to ensure your numbers work, and use round() to format the
    #final cost to 2 decimal places.
print(8/2)