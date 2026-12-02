#Jarrett Snavely, program that counts vowels in a string

# put the file that is to be read here
vowel_file = "aesop.txt"

#Use a with statement to open the file and close it automatically
with open(vowel_file,"r") as open_file:
    
    #have the program read the file
        file_contents = open_file.read()
    
        #use .lower to convert all the letters to lowercase
        #Rremove the comment if you want to find the number of capitalized "the's" as well as uncapitalized "the's"
        #file_contents = file_contents.lower()

        #for statement to remove possible characters
        for characters in ", . ! : ; ":
                file_contents = file_contents.replace(characters, " ")

        
        word_count = file_contents.split().count("the")
        #print("The word 'the' appears this many times:", word_count)
        
        #writing the results to theresults.txt
        with open("theresults.txt", "w") as write_file:
                write_file.write("The word 'the' appears this many times: " + str(word_count))
        print("The answers have been written to 'theresults.txt'")
#end of the program
