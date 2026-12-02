#Jarrett Snavely, program that counts vowels in a string and writes the results to resultsTEST.txt

# put the file that is to be read here
vowel_file = "aesop.txt"

#Use a with statement to open the file and close it automatically
with open(vowel_file,"r") as open_file:
    
    #have the program read the file
        file_contents = open_file.read()
    
        #use .lower to convert all the letters to lowercase
        file_contents = file_contents.lower()

        #Use the count() function to find the ammout of times that each vowel is in the file   
        #Use a print statement to display the number of each character
    
        #Use a statement to find the total amount of a's in the file
        amount_a = file_contents.count("a") 
        print("Number of a's in the file:", amount_a)    
        
        #Use a statement to find the total amount of e's in the file
        amount_e = file_contents.count("e")
        print("Number of e's in the file:", amount_e)
        
        #Use a statement to find the total amount of i's in the file
        amount_i = file_contents.count("i") 
        print("Number of i's in the file:", amount_i) 
        
        #Use a statement to find the total amount of o's in the file
        amount_o = file_contents.count("o") 
        print("Number of o's in the file:", amount_o) 
        
        #Use a statement to find the total amount of u's in the file
        amount_u = file_contents.count("u") 
        print("Number of u's in the file:", amount_u) 
        
        #Use a print statement to calculate the total number of vowels
        print("The total amount of vowels is:", amount_a + amount_e + amount_i + amount_o + amount_u)
        
#End of Program that finds the vowels

#Write the count of the vowels to results.txt
with open(vowel_file,"r") as open_file:
    #in_file = open(vowel_file, "r")
    file_contents = open_file.read().lower()
    amount_a = file_contents.count("a")
    amount_e = file_contents.count("e")
    amount_i = file_contents.count("i")
    amount_o = file_contents.count("o") 
    amount_u = file_contents.count("u")
    total_vowels = amount_a + amount_e + amount_i + amount_o + amount_u
    
    with open("resultsTEST.txt","w") as out_file:

        #use the write function to write the results to resultsTEST.txt
        out_file.write("Number of a's in the file:" + str(amount_a) + "\n") 
        out_file.write("Number of e's in the file:" + str(amount_e) + "\n") 
        out_file.write("Number of i's in the file:" + str(amount_i) + "\n") 
        out_file.write("Number of o's in the file:" + str(amount_o) + "\n") 
        out_file.write("Number of u's in the file:" + str(amount_u) + "\n") 
        out_file.write("Total number of vowels in the file:" + str(total_vowels) + "\n") 
     
    #End of the writing program

#End of entire program