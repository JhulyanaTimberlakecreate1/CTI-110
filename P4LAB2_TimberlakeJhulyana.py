# Jhulyana Timberlake
# 12/7/26
# P4LAB2
# Use while loop and for loop together

#Get integer from user
#Determine is integer is positive or negative
# if number is positive, display multiplication table
# if number is negative, tell user program cannot accept it
# Ask user to run again 
#If yes, run program
#If no, end program

run_again = 'yes'

while run_again != 'no':
    user_num = int(input("Enter an integer: "))
      #display multiplication for that value and range (1-12)
    if user_num >= 0:
        for item in range(1, 13):
            print(f"{user_num} * {item} = {user_num * item}")
    else:
        print("Program cannot accept negative numbers.")

    run_again = input("Would you like to run the program again?: ")

#Loop has broken. user entered no
print("program has ended. Thank you for using the program.")
    