#Jarrett Snavely, Aesopes Fables 3 lab

#Inport the aesopes file
word_file = "aesop.txt"
#Test file
#word_file = "short_story.txt"

#Use a with statement to open the file for reading
with open(word_file, "r") as open_file:
    #Reads file and converts all the letters to lowercase
    file_contents = open_file.read().lower()

    #For loop to get rid of all special characters
    for special_character in "! , . ? / ; :":
        file_contents = file_contents.replace(special_character, " ")

    #for loop to get rid of all the double quotes
    for double_quotes in '"':
        file_contents = file_contents.replace(double_quotes, '')
    

    #remove the apostrophe from the words
    file_contents = file_contents.replace("'", "")

    #Use the .split function to seperate all the individual works in the file
    file_contents = file_contents.split()
    
    
    #Write a dictionary that has every word in the Aesope's fable file
    #Count each time that each work occurs by incrementing the value each time the work occurs.
    #Replace the previous value in the dictionary 
    word_counts = {}
    for word in file_contents:
       word_counts[word] = word_counts.get(word, 0) + 1
    
    #print(word_counts) #test to see if each word prints
   
    #Output the number of times that each word occurs in the aseops file and the key that it is associated with
    #This would be used to print the results in the terminal
    #for k,v in word_counts.items():
       #print(k,v) #Test to see if it works
    
    ''' #This section worked with a small file but not the large one
    #open another file to sort the values of each key based on largest to smallest
    sort_file = open("aesope_sorted.txt", "w")

    #for statement to write the key and value into  aesope_sorted.txt
    for k, v in word_counts.items():
        Key_and_Value = str(v) + " " + k + "\n"
        sort_file.write(Key_and_Value)
        #print(Key_and_Value) # print statement to see if it works
    sort_file.close()
    #End of for loop


    #with statement to open aesope_sorted.txt and sort the word occurrances from largest to smallest
    with open("aesope_sorted.txt", "r") as open_file:
        lines = open_file.readlines()
        sorted_lines = sorted(lines, key = lambda line: int(line.split(maxsplit=1)[0]), reverse=True)
    '''
    #Stetement that will sort the dictionary directly
    #Since the sorting files didn't fully work, I found this method to work
    sorted_words = sorted(word_counts.items(), key=lambda item: item[1], reverse=True)
    
    with open("aesope.out", "w") as write_file:
        write_file.writelines(f"{count} {word} \n" for word, count in sorted_words)

    print("The results have been written to aesope.out.")

#End of the Program
