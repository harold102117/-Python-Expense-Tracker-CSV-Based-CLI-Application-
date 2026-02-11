#Displaying hello World word and string

print("Hello World")

word = input("Enter a word you want to say: ")

print(f"I want to say {word} ")

# Sum two number 

num1 = 5
num2 = 6

print(f"{num1} + {num2}")

# find the square root

try:
    number = float(input("Enter a number you want to know the square root : "))
    sqr_num = number ** 0.5

    print(f"The sqaure root of {number} is : {sqr_num}")

except ValueError:
    print("Invalid input. Enter a number only!")