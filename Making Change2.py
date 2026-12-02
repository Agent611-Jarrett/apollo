# making change to put into Lab# 4

dollars = 100
quarters = 25
dimes = 10
nickels = 5
pennies = 1

# the program

amount_paid = float(input("Amount paid: $"))
price_candy = float(input("Candy price: $"))

#Calculat change in dollars, then convert to total cents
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

#end of program
