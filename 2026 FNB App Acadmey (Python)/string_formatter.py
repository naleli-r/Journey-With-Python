first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")
bio = input("Enter a short bio about yourself: ")

username = f"{first_name[0]}{last_name}".lower() #remember to put the .lower() method outside the f-string

full_name = f"{first_name} {last_name}".title()

#remove the whitespaces from the bio
stripped_bio = bio.strip()

#length of the bio after the whitespaces have been removed
bio_len = len(stripped_bio)

#replace "I am" with "I'm" in the bio
final_bio = stripped_bio.replace("I am", "I'm")

print(f"Hello {full_name}, your username is {username} and below you will find your bio: \n{final_bio} \nThe number of characters in your bio is {bio_len}.")