# Name: KA
# Code Name: Grade Analyzer
#
# Reflection:
#
# 1. What did you like about this assignment?
# I liked learning how Python can calculate test averages and assign
# letter grades. I also liked being able to give the user the option
# to drop the lowest test score.
#
# 2. What did you struggle with?
# I struggled with finding the lowest test score using if/elif/else
# statements instead of using the min() function. I also had to make
# sure the average was calculated only one time.
#
# 3. How did you figure out how to drop the lowest grade?
# I compared the four test scores using if/elif/else statements.
# Once I identified the lowest score, I subtracted it from the total
# and divided by three. If the user chose N, I used all four scores
# and divided by four. I used one average variable.
#
# 4. List three things you learned:
# 1. How to collect input and convert it into whole numbers.
# 2. How to compare numbers using if/elif/else statements.
# 3. How to calculate an average and determine a letter grade.


# Ask for the person's name
strNameKA = input("Name of person that we are calculating the grades for: ")

# Get four test scores as whole numbers
iTest1KA = int(input("Test 1: "))
iTest2KA = int(input("Test 2: "))
iTest3KA = int(input("Test 3: "))
iTest4KA = int(input("Test 4: "))

# Validate that all test scores are greater than zero
if iTest1KA <= 0 or iTest2KA <= 0 or iTest3KA <= 0 or iTest4KA <= 0:
    print("Test scores must be greater than 0")
    raise SystemExit

# Ask whether the lowest grade should be dropped
strDropLowestKA = input("Do you wish to Drop the Lowest Grade Y or N? ").upper()

# Validate the user's response
if strDropLowestKA != "Y" and strDropLowestKA != "N":
    print("Enter Y or N to Drop the Lowest Grade.")
    raise SystemExit

# Calculate the total based on the user's choice
if strDropLowestKA == "Y":

    # Identify the lowest test score using conditional statements
    if iTest1KA <= iTest2KA and iTest1KA <= iTest3KA and iTest1KA <= iTest4KA:
        iLowestKA = iTest1KA

    elif iTest2KA <= iTest1KA and iTest2KA <= iTest3KA and iTest2KA <= iTest4KA:
        iLowestKA = iTest2KA

    elif iTest3KA <= iTest1KA and iTest3KA <= iTest2KA and iTest3KA <= iTest4KA:
        iLowestKA = iTest3KA

    else:
        iLowestKA = iTest4KA

    # Remove the lowest score and use the remaining three scores
    iScoreTotalKA = iTest1KA + iTest2KA + iTest3KA + iTest4KA - iLowestKA
    iScoreCountKA = 3

else:
    # Use all four test scores
    iScoreTotalKA = iTest1KA + iTest2KA + iTest3KA + iTest4KA
    iScoreCountKA = 4

# Calculate the average only one time
fAverageKA = iScoreTotalKA / iScoreCountKA

# Determine the letter grade
if fAverageKA >= 97.0:
    strLetterGradeKA = "A+"

elif fAverageKA >= 94.0:
    strLetterGradeKA = "A"

elif fAverageKA >= 90.0:
    strLetterGradeKA = "A-"

elif fAverageKA >= 87.0:
    strLetterGradeKA = "B+"

elif fAverageKA >= 84.0:
    strLetterGradeKA = "B"

elif fAverageKA >= 80.0:
    strLetterGradeKA = "B-"

elif fAverageKA >= 77.0:
    strLetterGradeKA = "C+"

elif fAverageKA >= 74.0:
    strLetterGradeKA = "C"

elif fAverageKA >= 70.0:
    strLetterGradeKA = "C-"

elif fAverageKA >= 67.0:
    strLetterGradeKA = "D+"

elif fAverageKA >= 64.0:
    strLetterGradeKA = "D"

elif fAverageKA >= 60.0:
    strLetterGradeKA = "D-"

else:
    strLetterGradeKA = "F"

# Display the final results
print(strNameKA, "test average is:", format(fAverageKA, ".1f"))
print("Letter Grade for the test is:", strLetterGradeKA)
