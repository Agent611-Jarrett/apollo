#Jarrett Snavely, counting numbers from the big file
# Lab #6

random_num_file = "random_numbers_big.txt"
line_count = 0
with open(random_num_file, "r") as open_file:

    #For statement to count the number of lines in the file
    for integer in open_file:
        line_count += 1
#printing the number of intgers(lines)
print(f"Total integers: {line_count}")

    #Compair each integer with eachother to get the greatist and the smallist
    #Is there a built in function in python that gets the max interger and smalles integer?

#Printing the largest integer in the file
with open(random_num_file, "r") as open_file: 
    largest_int = 0
    for integer in open_file:
        
        if largest_int < int(integer):
          #if 0 is greater than 173
            #then run code
            largest_int = int(integer)
    print("The largest integer in the file is:", largest_int)
            #print("Hi")

#printing the smallist integer in the file
with open(random_num_file, "r") as open_file: 
    smallest_int = 100000000
    for integer in open_file:

        if smallest_int > int(integer):
            #if 100000000 is > 173
            #then run code
            smallest_int = int(integer)
    print("The smallist integer in the file is:", smallest_int)