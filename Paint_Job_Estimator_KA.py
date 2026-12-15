# Name: Kendra Anim
# Assignment: Paint Job Estimator
# Professor: Brian Candido

import math


def getFloatInput(sPromptKA):
    """Get a positive floating-point value from the user."""
    while True:
        try:
            fValueKA = float(input(sPromptKA))
            if fValueKA > 0:
                return fValueKA
            print("Please enter a number greater than zero.")
        except ValueError:
            print("Invalid input. Please enter a numeric value.")
    # KA


def getGallonsOfPaint(fWallSpaceKA, fFeetPerGallonKA):
    """Return the number of whole gallons needed, rounded up."""
    iGallonsKA = math.ceil(fWallSpaceKA / fFeetPerGallonKA)
    return iGallonsKA
    # KA


def getLaborHours(fLaborHoursPerGallonKA, iTotalGallonsKA):
    """Calculate the total labor hours."""
    fTotalLaborHoursKA = fLaborHoursPerGallonKA * iTotalGallonsKA
    return fTotalLaborHoursKA
    # KA


def getLaborCost(fTotalLaborHoursKA, fLaborChargePerHourKA):
    """Calculate the total labor cost."""
    fLaborCostKA = fTotalLaborHoursKA * fLaborChargePerHourKA
    return fLaborCostKA
    # KA


def getPaintCost(iTotalGallonsKA, fPaintPriceKA):
    """Calculate the total paint cost."""
    fPaintCostKA = iTotalGallonsKA * fPaintPriceKA
    return fPaintCostKA
    # KA


def getSalesTax(sStateKA, fSubtotalKA):
    """Calculate sales tax using the state rates listed in the assignment."""
    sStateKA = sStateKA.strip().upper()

    if sStateKA == "CT":
        fTaxRateKA = 0.06
    elif sStateKA == "MA":
        fTaxRateKA = 0.0625
    elif sStateKA == "ME":
        fTaxRateKA = 0.085
    elif sStateKA == "NH":
        fTaxRateKA = 0.0
    elif sStateKA == "RI":
        fTaxRateKA = 0.07
    elif sStateKA == "VT":
        fTaxRateKA = 0.06
    else:
        fTaxRateKA = 0.0

    fSalesTaxKA = fSubtotalKA * fTaxRateKA
    return fSalesTaxKA
    # KA


def showCostEstimate(iTotalGallonsKA, fTotalLaborHoursKA,
                     fPaintCostKA, fLaborCostKA,
                     fSalesTaxKA, sLastNameKA):
    """Display the estimate and write it to the customer's output file."""
    fTotalCostKA = fPaintCostKA + fLaborCostKA + fSalesTaxKA

    sOutputKA = (
        f"Gallons of paint: {iTotalGallonsKA}\n"
        f"Hours of labor: {fTotalLaborHoursKA:.1f}\n"
        f"Paint charges: ${fPaintCostKA:,.2f}\n"
        f"Labor charges: ${fLaborCostKA:,.2f}\n"
        f"Tax: ${fSalesTaxKA:,.2f}\n"
        f"Total cost: ${fTotalCostKA:,.2f}\n"
    )

    print(sOutputKA)

    sFileNameKA = sLastNameKA + "_PaintJobOutput.txt"
    with open(sFileNameKA, "w", encoding="utf-8") as oFileKA:
        oFileKA.write(sOutputKA)

    print(f"File: {sFileNameKA} was created.")
    # KA


def main():
    """Collect input, calculate the estimate, and display/save the results."""
    fWallSpaceKA = getFloatInput("Enter wall space in square feet: ")
    fPaintPriceKA = getFloatInput("Enter paint price per gallon: ")
    fFeetPerGallonKA = getFloatInput("Enter feet per gallon of paint: ")
    fLaborHoursPerGallonKA = getFloatInput(
        "How many labor hours per gallon: "
    )
    fLaborChargePerHourKA = getFloatInput("Labor charge per hour: ")

    sStateKA = input("State job is in: ").strip().upper()
    sLastNameKA = input("Customer last name: ").strip()

    iTotalGallonsKA = getGallonsOfPaint(
        fWallSpaceKA, fFeetPerGallonKA
    )
    fTotalLaborHoursKA = getLaborHours(
        fLaborHoursPerGallonKA, iTotalGallonsKA
    )
    fLaborCostKA = getLaborCost(
        fTotalLaborHoursKA, fLaborChargePerHourKA
    )
    fPaintCostKA = getPaintCost(
        iTotalGallonsKA, fPaintPriceKA
    )

    fSubtotalKA = fPaintCostKA + fLaborCostKA
    fSalesTaxKA = getSalesTax(sStateKA, fSubtotalKA)

    showCostEstimate(
        iTotalGallonsKA,
        fTotalLaborHoursKA,
        fPaintCostKA,
        fLaborCostKA,
        fSalesTaxKA,
        sLastNameKA
    )
    # KA


if __name__ == "__main__":
    main()
