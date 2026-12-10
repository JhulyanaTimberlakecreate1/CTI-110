#Jhulyana Timberlake
#12/1/2026
#P2LAB2
#Using dictionaries

cars = { ' Camaro' : 18.21, 'Prius' :52.36, 'Model S' :110, 'Silverado' :26}

#Get keys from the dictionary
cars_keys = cars.keys()

print(cars_keys)

print(*cars_keys, sep = ", ")

#Get a car from user
car_name = input("Enter a car name to see it's MPG: ")

#Get mpg for the given car name
mpg = cars[car_name]

print(f"The {car_name} gets {mpg} miles per gallon.")

#Get miles from user
miles_driven = float(input(f"How many miles will you drive the {car_name}? "))

#Calculate
gallons_needed = miles_driven/mpg

#Display results
print(f"{gallons_needed:.2f} galllon(s) of gas are needed to drive the {car_name} {miles_driven} miles")