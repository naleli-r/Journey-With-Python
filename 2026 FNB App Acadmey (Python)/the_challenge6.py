friend = {"Eve":"0819696869", "Amber":"0769896964", "Mark":"0692526342"}

user_input = input("Enter the name of the friend: ").title()
if user_input in friend:
    print(f"Found! {user_input}'s number is {list(friend.values())[1]}.")
else:
    print("Contact not found.")

print(friend.items())