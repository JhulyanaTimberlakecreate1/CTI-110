# Jhulyana Timberlake
# 12/1/2026
# P2HW1 - Travel Expenses
# This program calculates and displays travel expenses.

# Ask the user to enter their initial budget.
# Get user input
budget = float(input("Enter Budget: "))

# Ask the user to enter their travel destination.
destination = input("\nEnter your travel destination: ")

# Ask the user to enter the amount they expect to spend on fuel.
fuel = float(input("\nHow much do you think you will spend on gas? "))

# Ask the user to enter the amount they expect to spend on accommodation.
accommodation = float(input("\nApproximately, how much will you need for accommodation/hotel? "))

# Ask the user to enter the amount they expect to spend on food.
food = float(input("\nLast, how much do you need for food? "))

# Calculate remaining balance
remaining_balance = budget - fuel - accommodation - food

# Display travel expenses
print("\n---------------Travel Expenses----------------")

print(f"{'Location:':<20}{destination}")
print(f"{'Initial Budget:':<20}${budget:.2f}")
print(f"{'Fuel:':<20}${fuel:.2f}")
print(f"{'Accommodation:':<20}${accommodation:.2f}")
print(f"{'Food:':<20}${food:.2f}")

print("-----------------------------------------------")

# Display remaining balance
print(f"\nRemaining Balance:  ${remaining_balance:.2f}")
