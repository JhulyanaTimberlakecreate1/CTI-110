
# Jhulyana Timberlake
# 12/7/26
# P4HW1 - Score List
# This program collects test scores, validates them, drops the lowest
# score, calculates the average, and displays the letter grade.

# Ask the user how many scores they want to enter
# Create an empty list to store scores
# Use a loop to collect each score
# Check if the score is between 0 and 100
# If invalid, display an error and ask again
# If valid, add the score to the list
# Find and display the lowest score
# Remove the lowest score from the list
# Display the modified score list
# Calculate and display the average
# Determine and display the letter grade

# Ask user how many scores they want to enter
num_scores = int(input("How many scores do you want to enter? "))

# Create an empty list for scores
scores = []

# Collect scores using a loop
for i in range(num_scores):

    score = float(input(f"Enter score #{i + 1}: "))

    # Validate the score
    while score < 0 or score > 100:

        print()
        print("INVALID Score entered!!!!")
        print("Score should be between 0 and 100")

        score = float(input(f"Enter score #{i + 1} again: "))

    # Add valid score to the list
    scores.append(score)

# Find the lowest score
lowest_score = min(scores)

# Display lowest score
print()
print("---------------Results---------------")
print(f"Lowest Score  : {lowest_score}")

# Remove lowest score from list
scores.remove(lowest_score)

# Display modified score list
print(f"Modified List : {scores}")

# Calculate average of modified list
average = sum(scores) / len(scores)

# Display average
print(f"Scores Average: {average:.2f}")

# Determine letter grade
if average >= 90:
    grade = "A"
elif average >= 80:
    grade = "B"
elif average >= 70:
    grade = "C"
elif average >= 60:
    grade = "D"
else:
    grade = "F"

# Display letter grade
print(f"Grade         : {grade}")
print("-------------------------------------")
