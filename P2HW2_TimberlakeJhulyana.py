
# Jhulyana Timberlake
# 12/1/2026
# P2HW2 - List
# This program collects six module grades and displays
# the lowest grade, highest grade, sum, and average.

# Get grades from user
module1 = float(input("Enter grade for Module 1: "))
module2 = float(input("Enter grade for Module 2: "))
module3 = float(input("Enter grade for Module 3: "))
module4 = float(input("Enter grade for Module 4: "))
module5 = float(input("Enter grade for Module 5: "))
module6 = float(input("Enter grade for Module 6: "))

# Store grades in a list
grades = [module1, module2, module3, module4, module5, module6]

# Calculate results
lowest_grade = min(grades)
highest_grade = max(grades)
sum_grades = sum(grades)
average_grade = sum_grades / 6

# Display results
print("\n-------------Results-------------")
print(f"{'Lowest Grade:':<22}{lowest_grade}")
print(f"{'Highest Grade:':<22}{highest_grade}")
print(f"{'Sum of Grades:':<22}{sum_grades}")
print(f"{'Average:':<22}{average_grade:.2f}")
print("----------------------------------")
