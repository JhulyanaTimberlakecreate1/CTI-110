# Jhulyana Timberlake
# 12/2/26
# P3HW1 - Debugging
# This program accepts six module grades, finds the lowest and highest grades,
# calculates the sum and average, and displays the corresponding letter grade.

# Create an empty list to store the six module grades.
grades = []

# Ask the user to enter a grade for each of the six modules.
# Get six grades from the user and store them in the list.
for module in range(1, 7):
    grade = float(input(f"Enter grade for Module {module}: "))
    grades.append(grade)

# Calculate the grade statistics.
lowest_grade = min(grades)
highest_grade = max(grades)
sum_of_grades = sum(grades)
average = sum_of_grades / len(grades)

# Determine the letter grade from the average.
if average >= 90:
    letter_grade = "A"
elif average >= 80:
    letter_grade = "B"
elif average >= 70:
    letter_grade = "C"
elif average >= 60:
    letter_grade = "D"
else:
    letter_grade = "F"

# Display the results.
print()
print("---------------Results---------------")
print(f"Lowest Grade:       {lowest_grade:.1f}")
print(f"Highest Grade:      {highest_grade:.1f}")
print(f"Sum of Grades:      {sum_of_grades:.1f}")
print(f"Average:            {average:.2f}")
print("-------------------------------------")
print(f"Your grade is: {letter_grade}")
