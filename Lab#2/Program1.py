#Jarrett Snavely, Lab #3, sorting 3 numbers a, b and c

#Prompt the user to enter 3 intergers
print("Enter a whole number:")
a = int(input())
print("Enter a second whole number:")
b = int(input())
print("Enter a third whole number:")
c = int(input())

#Program prints the 3 entered intergers
print("User entered 3 numbers:", a, b, c)

#Main program that sorts the 3 entered numbers from smallest to greatist
#compare variable "a" to all other variables in order
if a > b:
    a, b = b, a
if b > c:
    b, c = c, b
if a > b:
    a, b = b, a
if a > c:
    a, c = c, a
#Print the sorted numbers

print("The 3 numbers sorted from smallist to greatist are:", a, b, c)

        


      
