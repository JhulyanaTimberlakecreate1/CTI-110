
# Jhulyana Timberlake
# 12/7/26
# P4HW2 - Employee Salary
# This program calculates regular pay, overtime pay, and gross pay
# for multiple employees and displays totals when finished.


# Initialize totals
employee_count = 0
total_overtime_pay = 0
total_regular_pay = 0
total_gross_pay = 0

# Get employee name
employee_name = input('Enter employee\'s name or "Done" to terminate: ')

# Process employees until Done is entered
while employee_name != "Done":

    # Get employee information
    hours_worked = float(input(f"How many hours did {employee_name} work? "))
    pay_rate = float(input(f"What is {employee_name}'s pay rate? "))

    # Calculate regular and overtime pay
    if hours_worked > 40:
        overtime_hours = hours_worked - 40
        regular_pay = 40 * pay_rate
        overtime_pay = overtime_hours * (pay_rate * 1.5)

    else:
        overtime_hours = 0
        regular_pay = hours_worked * pay_rate
        overtime_pay = 0

    # Calculate gross pay
    gross_pay = regular_pay + overtime_pay

    # Update totals
    total_overtime_pay = total_overtime_pay + overtime_pay
    total_regular_pay = total_regular_pay + regular_pay
    total_gross_pay = total_gross_pay + gross_pay
    employee_count = employee_count + 1

    # Display employee information
    print()
    print(f"Employee name:   {employee_name}")
    print()
    print("Hours Worked   Pay Rate   OverTime   OverTime Pay   RegHour Pay   Gross Pay")
    print("----------------------------------------------------------------------------")
    print(f"{hours_worked:<15.1f}{pay_rate:<11.2f}{overtime_hours:<11.1f}"
          f"{overtime_pay:<15.2f}${regular_pay:<14.2f}${gross_pay:.2f}")
    print()

    # Ask for next employee
    employee_name = input('Enter employee\'s name or "Done" to terminate: ')

# Display final totals
print()
print(f"Total number of employees entered: {employee_count}")
print(f"Total amount paid for overtime: ${total_overtime_pay:.2f}")
print(f"Total amount paid for regular hours: ${total_regular_pay:.2f}")
print(f"Total amount paid in gross: ${total_gross_pay:.2f}")
