#Jarrett Snavely
#Game 1 Code
#In-class game to have the user guess the number

#The program
import random

start = "Y"
while start == "Y":

    generated_num = random.randint(1,100)
    
    while True:  
        user_input = int(input("Enter your number guess:" ))
        #compairing the user input to the generated number
        if user_input == generated_num:
            print("Correct answer!")
            break
        elif user_input > generated_num:
            print("Guess a Lower number")
        else: 
            print("Guess a Higher number")
    #End of the loop
    start = input("Play again? Enter Y to continue playing! Press Q to quit: ").strip().upper()

print("Thanks for Playing!")

#End of the program
    
