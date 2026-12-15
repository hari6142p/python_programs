#Build an atm console 
b=10000
while True:
    print("ATM MENU")
    print("ENTER 1 TO CHECK BALANCE")
    print("ENTER 2 DEPOSIT MONEY")
    print("ENTER 3 TO WITHDRAW MONEY")
    print("ENTER 4 TO EXIT")
    a=int(input())
    if a==1:
        print(f"Your current balance is : {b} Rupees")
        input("\nPress Enter to return to MENU...")
        print("\n \n")
    elif a==2:
        d=int(input("Enter the amount to deposit"))
        if d<=0:
            print("invalid entry")
        else:
            b=b+d
            print(f"Your current balance is : {b} Rupees")
        input("\nPress Enter to return to MENU...")
        print("\n \n")
    elif a==3:
        e=int(input("Enter the amount to withdraw"))
        if e<=0:
            print("invalid entry")
        elif e>b:
            print("withdrawal amt exceeds balance")
        else:
            b=b-e
            print("Withdrawal Sucessful")
            print(f"Remaining balance is : {b} Rupees")  
        input("\nPress Enter to return to MENU...")
        print("\n \n")
    elif a==4:
        break
    else:
        print("Invalid entry")
         
    
    
