#Jarrett Snavely, In class assignment, Lab#8

#Function that prompts the user to enter a number
#Return the number result to the main program
def AskUser(user_prompt):
    EndValue = int(input(user_prompt))
    return EndValue

#function that used AskUser function to add up all the integers from 1 to the number that they entered
#returns the result to the main program
def AddItUp(EndValue): 
    Total = 0
    number = 1
    
    while number <= EndValue:
        Total = Total + number
        number = number + 1
    
    return Total

#function that opens a the file "results.txt" and writes "EndValue" and "Result" to the file
#Then closes the file
def WritetoFile(EndValue, Result):
    out_file = open("results.txt", "w")
    out_file.write("EndValue: " + str(EndValue) + "\n")
    out_file.write("Result: " + str(Result) + "\n")
    out_file.close()

#Main program
EndValue = AskUser("Enter a whole number: ")
print("EndValue: ", EndValue)

Result = AddItUp(EndValue)
print("Result:", Result)

WritetoFile(EndValue, Result)
print("The values of 'EndValue' and 'Results' have been written in 'results.txt'")