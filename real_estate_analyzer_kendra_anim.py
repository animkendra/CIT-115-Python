# Name: Kendra Anim  # KA
# Assignment: Real Estate with Lists  # KA
#
# Reflection:  # KA
# I liked learning how Python lists can store multiple property sale prices  # KA
# and make calculations easier.  # KA
#
# I struggled most with understanding how to calculate the median and  # KA
# how to validate user input.  # KA
#
# A list is a collection of values stored in one variable. Python allows  # KA
# us to add, remove, sort, and access values.  # KA
#
# A list could be used in a previous project to store student grades  # KA
# and calculate their class average.  # KA


# Function to request and validate a positive number  # KA
def getFloatInput(promptKA):  # KA
    while True:  # KA
        try:  # KA
            valueKA = float(input(promptKA))  # KA
            if valueKA > 0:  # KA
                return valueKA  # KA
            else:  # KA
                print("Input a number that is greater than 0.")  # KA
        except ValueError:  # KA
            print("Input a valid number.")  # KA


# Function to calculate the median  # KA
def getMedian(salesListKA):  # KA
    sortedListKA = sorted(salesListKA)  # KA
    countKA = len(sortedListKA)  # KA

    if countKA % 2 == 1:  # KA
        middleKA = countKA // 2  # KA
        medianKA = sortedListKA[middleKA]  # KA
    else:  # KA
        middleKA = countKA // 2  # KA
        medianKA = (sortedListKA[middleKA - 1] + sortedListKA[middleKA]) / 2  # KA

    return medianKA  # KA


# Main program  # KA
def main():  # KA
    salesListKA = []  # KA

    # Collect property sale prices  # KA
    while True:  # KA
        salesPriceKA = getFloatInput("Enter property sales value: ")  # KA
        salesListKA.append(salesPriceKA)  # KA

        while True:  # KA
            anotherKA = input("Enter another value Y or N: ").strip().upper()  # KA
            if anotherKA == "Y":  # KA
                break  # KA
            elif anotherKA == "N":  # KA
                break  # KA
            else:  # KA
                print("Please enter Y or N.")  # KA

        if anotherKA == "N":  # KA
            break  # KA

    # Sort the list and display property values  # KA
    salesListKA.sort()  # KA
    for indexKA, priceKA in enumerate(salesListKA, start=1):  # KA
        print(f"Property {indexKA} $ {priceKA:,.2f}")  # KA

    # Calculate summary statistics  # KA
    minimumKA = min(salesListKA)  # KA
    maximumKA = max(salesListKA)  # KA
    totalKA = sum(salesListKA)  # KA
    averageKA = totalKA / len(salesListKA)  # KA
    medianKA = getMedian(salesListKA)  # KA
    commissionKA = totalKA * 0.03  # KA

    # Display results  # KA
    print(f"Minimum:     $ {minimumKA:,.2f}")  # KA
    print(f"Maximum:     $ {maximumKA:,.2f}")  # KA
    print(f"Total:       $ {totalKA:,.2f}")  # KA
    print(f"Average:     $ {averageKA:,.2f}")  # KA
    print(f"Median:      $ {medianKA:,.2f}")  # KA
    print(f"Commission:  $ {commissionKA:,.2f}")  # KA


# Run the main program  # KA
if __name__ == "__main__":  # KA
    main()  # KA
