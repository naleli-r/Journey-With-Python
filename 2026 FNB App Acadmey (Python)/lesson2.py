#tracking individual letters
name = "Python"
print(name[0]) #prints the first letter of the string...index 0 is the value in the first position of a string
print(name[-1]) #prints the last letter of the string   
print(name[2]) #prints the third letter of the string
#slicing
print(name[0:3]) #prints the first three letters of the string
print(name[-3:]) #prints the last three letters of the string, from 3rd index to the end

#using string methods
town = "  Jhb  "
print(town.upper())
print(town.lower())
print(town.strip()) #removes whitespace from the beginning and end of the string

print(town.replace("  ", "")) #self-explanatory, can use it to remove any whitespaces anywhere
print(town.replace("hb", "ohannesburg").strip()) #or anything wiht anything

#creating a proffesional system email generator
first = input("Enter your first name: ").strip() #in case you put whitespaces in
last = input("Enter your last name: ").strip() #the beginning/end of your name

username = f"{first[0]}{last}" #first letter of their name and their surname
print(f"Your email is: {username.lower()}@university.co.za")

username_wo_f = first[0]+last
print(username_wo_f)
print(username_wo_f.lower()+"@university.co.za")
#therefore, formatting...f-strings, are faster and easier to work with

#from notes, split()
people = "Muso, John, Bati"
print(people.split(", ")) #splits the string into a list of strings, using the comma and space as the delimiter
print(people.split(",")[0]) #prints the first name in the list, which is Muso
print(people.split()) #['Muso,', 'John,', 'Bati']
#seems to separate with comma because that's what is in the string, but if you don't specify a delimiter, it will split by whitespace
    #if you don't specify a delimiter, it will split by whitespace, but if you have commas in the string, it will treat them as part of the words. So in this case, it splits by whitespace and keeps the commas attached to the names.
see = "I like food"
print(see.split()) #['I', 'like', 'food']
print(see.split(", ")) #['I like food']
#split(what you want it to split by)...but it adds the commas because it's a list
print("food" in see)
print(see.find("z")) #returns -1 if the substring is not found

see_ag = "Harro*Again"
print(see_ag.split("*")) #['Harro', 'Again']

