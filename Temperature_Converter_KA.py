# Name: Kendra Anim
# Assignment: Temp Converter
# Reflection:
# I liked that this assignment let me use input, calculations, and conditional
# statements in one program. It was useful to see how the same temperature can
# be represented in two different scales.
#
# I struggled most with remembering which conversion formula to use and where
# to place the temperature limits. I checked the formulas and used conditions
# to make sure invalid temperatures were not converted.
#
# An if/else statement checks a condition and chooses between two paths.
# An if/elif/else statement checks multiple conditions in order and uses the
# first condition that is true. I used if/elif/else because the program needs
# to distinguish between Fahrenheit, Celsius, and an invalid unit.
#
# Three things I learned:
# 1. How to convert input into a numeric data type.
# 2. How to use conditional statements to control a program.
# 3. How to format a calculated number to one decimal place.

print("Prof. C's Temp Converter")

tempEnteredKA = float(input("Enter a temperature: "))
tempScaleKA = input("Is the temp F for Fahrenheit or C for Celsius? ")

if tempScaleKA == "F" or tempScaleKA == "f":
    if tempEnteredKA > 212:
        print("Temp can not be > 212")
    else:
        tempConvertedKA = (5.0 / 9.0) * (tempEnteredKA - 32)
        print("The Celsius equivalent is: {:.1f}".format(tempConvertedKA))

elif tempScaleKA == "C" or tempScaleKA == "c":
    if tempEnteredKA > 100:
        print("Temp can not be > 100")
    else:
        tempConvertedKA = (9.0 / 5.0) * tempEnteredKA + 32
        print("The Fahrenheit equivalent is: {:.1f}".format(tempConvertedKA))

else:
    print("You must enter a F or C")
