#The High-Score Tracker Game

while True:
    user_input = input("Enter a game score next to the flashing cursor: ")

    if user_input == "stop":
        print("Game session ended!")
        break
        user_input = input("Enter a game score next to the flashing cursor: ")
    else:
        score = int(user_input)
        if score > 100:
            print("Wow! That's a new high score.")
        else:
            print("Good try, keep playing!")

username = "" #empty so else should be evaluated
if username:
    print("not sure") 
else:
    print("either")