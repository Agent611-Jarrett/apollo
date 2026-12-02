#Jarrett Snavely Lab #2
#Making N1 better by making it ask for the user's name and making outputs more specific.

print("What is your name?")
user_name = input()
print("Enter a number")
num1 = int(input())
print("Enter another number")
num2 = int(input())
print("Enter a third number")
num3 = int(input())

# Adding the three numbers to get the sum

sum = num1 + num2 + num3

# Get the average by deviding the sum by 3

average = sum / 3

# Get the product by multiplying the three numbers together

product = num1 * num2 * num3

# Final outputs
print(user_name, "Entered 3 numbers,", num1, num2, num3)
print("The sum of the 3 numbers is", sum) 
print("The average of the 3 numbers is", average)
print("The product of the 3 numbers is", product)
