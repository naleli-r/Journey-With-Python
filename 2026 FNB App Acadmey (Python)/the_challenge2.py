password = input("Enter your password: ")

#reassign stripped version of the password to the same variable
password = password.strip()

first_letter = password[0]
last_letter = password[-1]

print(f"Your password hint: It starts with {first_letter.upper()} and ends with {last_letter.upper()}.") #method inside braces because the whole string does not need to be uppercased
