#Jarrett Snavely Lab #7 
#Program that writes a given amount of random numbers to a file then writes the sum and average of those numbers to a different file

#input random numbers
import random

#asking the user to enter an integer between 1 and 1000 and puts the number into the variable maxNumber
maxNumber = int(input("Enter a number between 1 and 1000: "))

#• opens a file for writing and name it randomfile.txt
with open("randomfile.txt", "w") as open_file_output:

    #generating maxNumber of integers using the random numbers function and write each to the file, one number per line.
    integers_max = random.sample(range(1, 1001), k = maxNumber) 

    #for loop to output each number on a seperate line
    for number in integers_max:
    #Write the integers to randomfile.txt
        open_file_output.write(str(number) + "\n")

    #print statement declairing that the numbers have been written into "randomfile.txt"
    print(maxNumber, "integers have been writen into 'randomfile.txt'")
    #open_file_output closes automatically
    #With statement complete 

#Beginning of the second part of the program

#open randomfile.txt for reading

with open("randomfile.txt", "r") as read_file:

    #read statement to read each line of the file
    file_contents = read_file.readlines()

    #calculate the sum and average of the numbers in the file using a for loop
    total = 0
    for line in file_contents:
        number = int(line)
        total = total + number
    #print("sum is: ", total)

    number_average = round(total / maxNumber, 2)
    #print("average is: ", number_average)

    #open a second file for writing, named results.txt
    with open("results.txt", "w") as results_file:

    #write the sum and average to results.txt with an appropriate message
        results_file.write(f"The sum of the {maxNumber} integers is: {total}\n")
        results_file.write(f"The average of the {maxNumber} integers is: {number_average}\n")  

    #print statement that tells the user that the results have been writen to results.txt
    print("The sum and the average of the", maxNumber, "integers have been writen to 'results.txt'")
#with statements close both files

#End of program
