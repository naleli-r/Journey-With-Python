#Contact Book

Action = int(input("Choose an action (1 = Add, 2 = Search, 3 = Delete, 4 = View All, 5 = Exit): "))
contacts = []

def add_contact():      
    name = input("Enter your name: ").title()
    phone = input("Enter your phone number: ")
    email = input("Enter your email address: ").lower()
    contact = {"name": name.title(), "phone": phone, "email":email.lower()}
    contacts.append(contact)
    print(f"{contact["name"]} has been added to contact list.")

def search_contact():
    searched = input("Enter the name you are searching for: ").title()
    for contact in contacts:
        if contact["name"] == searched:
            return contact #returns matching directory
    return None

def delete_contact(): 
    searched = input("Enter the name you are searching for: ").title()
    for contact in contacts:
        if contact["name"] == searched:
            contacts.remove(contact)
            print(f"Contact for {searched} as been deleted.")
            return
    print("Name is not in the list") #if contact is not in the list

def view_all():
    print("=" * 75)
    print(f"{"FINAL CONTACT BOOK":^75}") #centered
    print("=" * 75)

    print(f"{"Name":<25}{"Number":<25}{"Email":<25}")
    print("-" * 75)

    for contact in contacts:
        print(f"{contact["name"]:<24} {contact["phone"]:<24} {contact["email"]:<25}")
    print("=" * 75)

#call the methods
while Action != 5:
    if Action == 1:
        add_contact()
    elif Action == 2:
        result = search_contact()
        if result:
            print(result)
        else:
            print("Contact not found")
    elif Action == 3:
        delete_contact()
    elif Action == 4:
        view_all()
    Action = int(input("Choose an action (1 = Add, 2 = Search, 3 = Delete, 4 = View All, 5 = Exit): "))