#Jarrett Snavely, counting numbers from a file and finding the largest and smallest integers 
#import to find the maxsize integer
#import sys
#finding the number of integers in the file
random_num_file = "random_numbers.txt"
line_count = 0
with open(random_num_file, "r") as open_file:

    #For statement to count the number of lines in the file
    for integer in open_file:
        line_count += 1
#printing the number of intgers(lines)
print(f"Total integers: {line_count}")

    #Compair each integer with eachother to get the greatist and the smallist
    
#Printing the largest integer in the file
with open(random_num_file, "r") as open_file: 
    largest_int = 0
    for integer in open_file:
        
        if largest_int < int(integer):
        
            largest_int = int(integer)
    print("The largest integer in the file is:", largest_int)

#printing the smallist integer in the file
with open(random_num_file, "r") as open_file: 
    smallest_int = 100000000000
    for integer in open_file:

        if smallest_int > int(integer):
        
            smallest_int = int(integer)
    print("The smallist integer in the file is:", smallest_int)