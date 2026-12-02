#Jarrett Snavely, counting numbers from a file

#instructions:
#opens the text file random_numbers.txt
#reads each line from the file
#counts the number of integers in the file
#finds the largest and smallest integer in the file
#when finished processing the entire file, close the file
#print the number of integers, the largest and smallest values
'''
#Program 1 using a for statement
kounter = 0
myFile = open("random_numbers.txt","r")
for s in myFile.readline():
    kounter = 0
    print(s)
    kounter += 1
print(kounter)
#end of the for loop

myFile.close()
'''
#Program 2 using a with statement, would prefer this program

myFile = "random_numbers.txt"
line_count = 0
with open(myFile, "r") as inFile: 
    for lines in myFile:
        line_count += 1

    #Compair each integer with eachother to ge the greatist and the smallist

    print()
print(f"Total lines: {line_count}")



#use if statement to increment the next int by 1
#extra variable and update it so that is is equal to the thing before the kounter
