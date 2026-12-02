#Jarrett Snavely, program that counts vowels in a string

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
        
        word_count = file_contents.count("the")
        print("The word appears this many times:", word_count)