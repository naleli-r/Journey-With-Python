#The SMart ATM Withdrawal Simulator

balance = 500
withdrawal = float(input("How much money do you want to withdraw?: "))

if withdrawal <= balance:
    balance -= withdrawal
    print(f"Withdrawal successful! Remaining balance: {balance}.")
elif withdrawal <= 0:
    print(f"Invalid amount. You must withdraw more than R0.")
else:
    print("Declined. Insufficient funds.")

students=["you", "me"]
print(students[-1])