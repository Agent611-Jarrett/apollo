# Jarrett Snavely, Lab#2 program to get the sum average and product 
# Prompt the user to input a number

print("Enter a whole number: ")
num1 = int(input())
print("Enter another whole number: ")
num2 = int(input())
print("Enter another whole number: ")
num3 = int(input())

# Adding the three numbers to get the sum

sum = num1 + num2 + num3

# Get the average by deviding the sum by 3

average = sum / 3

# Get the product by multiplying the three numbers together

product = num1 * num2 * num3

print("Sum is: ", sum) 
print("Average is: ", average)
print("Product is: ", product)
