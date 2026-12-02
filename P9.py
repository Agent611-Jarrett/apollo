#Jarrett Snavely, Program for exceptions with making change program

dollars = 100
quarters = 25
dimes = 10
nickels = 5
pennies = 1

import sys

# the program
choice = "Y"
#while loop that will make the program run
while choice == "Y":
#Make a try block to add an exception that detects if special characters or letters are in the input
#IF there is an extra decimal place go to the except block
#If they do exist in the user input, display error message and bring the program to the beginning

    user_fail = "YES"
    while user_fail == "YES":
        try:

            amount_paid = float(input("Amount paid: $"))
            price_candy = float(input("Candy price: $"))
            user_fail = "NO"

        except ValueError:
            print("Bad input, letters or symbols are not allowed. Do not enter more than 1 '.'!")
            print("Try again.")
            continue

        #if statement to make sure that the amount paid is positive 
        if amount_paid <= 0:
            print("You cannot pay a negative value")
            print("Goodbye!")
            sys.exit()

        else:
            print(" ")
            
        #if statement to make sure that the user entered a positive candy value
        if price_candy <= 0:
            print(" ")
            print("Candy cannot have a negative value or be 0!")
            print("Goodbye!")
            sys.exit()

        else:
            print(" ")
        
        #if statement to detect if the user paid enough for the candy, if not, quit the program
        if amount_paid >= price_candy:
            print("Payment Accepted!")
            
        else:    
            print("The paid amount was not enough to pay for the candy.")
            print("Goodbye!")
            sys.exit()

    #The program that will actually process the payment and give the amount of change that the user needs
    #Calculate change in dollars, then convert to total cents
    change_amount = amount_paid - price_candy
    total_cents = int(round(change_amount * 100))
    print(f"Change to recieve: $ {change_amount:.2f}")

    #Coins needed for change
    #Finding how many dollars in change
    num_dollars = total_cents // dollars
    remaining_cents = total_cents % dollars
    print(f"Dollars in change: {num_dollars}")

    #finding how many quarters in change
    num_quarters = remaining_cents // quarters
    remaining_cents = remaining_cents % quarters
    print(f"Quarters in change:{num_quarters}")

    #amount_quarters = change_quarters // quarters
    #print(f"Quarters in change: {amount_quarters:.0f}")

    #Finding how many dimes in change
    num_dimes = remaining_cents // dimes
    remaining_cents = remaining_cents % dimes
    print(f"Dimes in change: {num_dimes}")

    #finding how many nickels in change
    num_nickels = remaining_cents // nickels
    remaining_cents = remaining_cents % nickels
    print(f"Nickels in change: {num_nickels}")

    #finding how many pennies in change
    num_pennies = remaining_cents // pennies
    remaining_cents = remaining_cents % pennies
    print(f"Pennies in change: {num_pennies}")

    #Ask the user if they want to do the program again
    choice= input("Enter Y to continue or Q to quit:" ).strip().upper()

#end of program
