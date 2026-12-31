# Naleli Ramashamole
# Program about frogs and toads
# 26 July 2022

no_frogs = int(input("Enter the number of frogs: \n"))
no_toads = int(input("Enter the number of toads: \n"))

state = ['Frog']*no_frogs+[' ']+ ['Toad']*no_toads
print(state)

if state[no_frogs+1] == [""]:
    state[no_frogs+1] = ['Frog']
    state[no_frog] =[""]
    print(state)
if state[no_frogs+1] != [""]:
    if state[no_frogs+2] == [""]:
        state[no_frogs+2] == ['Frog']
        print(state)
        
if state[no_frogs+1] == [""]:
    state[no_frogs+1] = ['Frog']
    state[no_frog] =[""]
    print(state)
if state[no_frogs+1] != [""]:
    if state[no_frogs+2] == [""]:
        state[no_frogs+2] == ['Frog']
        print(state)
else:
    print("Sorry, you've lost.")

