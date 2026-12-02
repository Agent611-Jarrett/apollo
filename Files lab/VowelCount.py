#Jarrett Snavely, program that counts vowels in a string and writes the results to results.txt

#Aesop's fables file to be read
vowel_file = "aesop.txt"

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
    
    with open("results.txt","w") as out_file:

        #use the write function to write the results to results.txt
        out_file.write("Number of a's in the file: " + str(amount_a) + "\n") 
        out_file.write("Number of e's in the file: " + str(amount_e) + "\n") 
        out_file.write("Number of i's in the file: " + str(amount_i) + "\n") 
        out_file.write("Number of o's in the file: " + str(amount_o) + "\n") 
        out_file.write("Number of u's in the file: " + str(amount_u) + "\n") 
        out_file.write("Total number of vowels in the file: " + str(total_vowels) + "\n") 

#Tell the user where the results are
print("Results have been writen in the file: 'results.txt'")
     
    #End of the writing program