# Name: Kendra Anim
# Assignment: Compound Interest Calculator

# This program calculates compound interest based on user input.

# Get information from the user
fPrincipalKA = float(input("Enter the principal amount: $"))
fInterestRateKA = float(input("Enter the annual interest rate (%): "))
iCompoundingTimesKA = int(input("Enter the number of times interest compounds per year: "))
fYearsKA = float(input("Enter the number of years: "))

# Convert the interest rate from a percentage to a decimal
fRateKA = fInterestRateKA / 100

# Calculate compound interest
fFinalAmountKA = fPrincipalKA * (1 + fRateKA / iCompoundingTimesKA) ** (iCompoundingTimesKA * fYearsKA)

# Calculate total interest earned
fInterestEarnedKA = fFinalAmountKA - fPrincipalKA

# Display the results
print("\n========== Compound Interest Results ==========")
print(f"{'Starting Principal:':<30} ${fPrincipalKA:>12,.2f}")
print(f"{'Annual Interest Rate:':<30} {fInterestRateKA:>12.2f}%")
print(f"{'Compounding Times Per Year:':<30} {iCompoundingTimesKA:>12}")
print(f"{'Number of Years:':<30} {fYearsKA:>12.2f}")
print("-" * 45)
print(f"{'Total Interest Earned:':<30} ${fInterestEarnedKA:>12,.2f}")
print(f"{'Final Account Balance:':<30} ${fFinalAmountKA:>12,.2f}")
print("=" * 45)
