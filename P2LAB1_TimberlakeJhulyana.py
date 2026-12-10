# Jhulyana Timberlake
# 12/1/2026
# P2LAB1
# The program will calculate the diameter, circumference, and area of a circle

#import math module to use the constan, math pi
import math

#Get radius from user
radius = float(input("Enter the radius of the circle: "))
print()

#Calculate the diameter
diameter = 2 * radius

#display the diameter with one decimal place
print(f"The diameter of the circle is {diameter:.1f}")

#calculate the circumference
circumference = 2 * math.pi * radius


#diplay circumference with 2 decimal places
print(f"The circumference of the circle is {circumference:.2f}")

#Calculate the area
area = math.pi * radius ** 2

#display the area with 3 decimal places
print(f"The area of the circle is {area:.3f}")