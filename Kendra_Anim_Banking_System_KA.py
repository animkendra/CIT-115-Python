# Name: Kendra Anim
# Assignment: Banking System - Educational Reference Example
#
# Reflection (complete these prompts in your own words):
# What did you like about this assignment?
# What did you struggle with?
# In 100-150 words, explain what you learned this semester and how
# previous coding assignments prepared you for this project.
#
# Note: The supplied assignment PDF explicitly says AI-generated code
# must not be submitted. This file is provided only as a study example.
#
# Code Name: Mini Banking System

# Account information
fBalanceKA = 0.0
lstTransactionsKA = []


def PromptForInput(sPromptKA):
    """Keep asking until the user enters a valid positive number."""
    while True:
        try:
            fAmountKA = float(input(sPromptKA))
            if fAmountKA > 0:
                return fAmountKA
            else:
                print("Enter a number that is > 0")
        except ValueError:
            print("Invalid input. Please enter a number.")


def Deposit():
    """Add a deposit to the balance and transaction history."""
    global fBalanceKA
    fDepositKA = PromptForInput("Enter deposit amount: ")
    fBalanceKA = fBalanceKA + fDepositKA
    lstTransactionsKA.append(("Deposited", fDepositKA))
    print(f"Deposit successful! New balance: $ {fBalanceKA:,.2f}")


def Withdraw():
    """Withdraw money only when sufficient funds are available."""
    global fBalanceKA
    fWithdrawalKA = PromptForInput("Enter withdrawal amount: ")

    if fWithdrawalKA <= fBalanceKA:
        fBalanceKA = fBalanceKA - fWithdrawalKA
        lstTransactionsKA.append(("Withdrew", fWithdrawalKA))
        print(f"Withdrawal successful! New balance: $ {fBalanceKA:,.2f}")
    else:
        print("Insufficient funds.")


def CheckBalance():
    """Display the current account balance."""
    print(f"Your current balance is: $ {fBalanceKA:,.2f}")


def TransactionHistory():
    """Display all recorded transactions in a simple boxed report."""
    print("Transaction History:")
    print("+" + "-" * 48 + "+")

    if len(lstTransactionsKA) == 0:
        print("| " + "No transactions recorded.".ljust(46) + "|")
    else:
        for sTypeKA, fAmountKA in lstTransactionsKA:
            sLineKA = f"{sTypeKA}:".ljust(18) + f"$ {fAmountKA:,.2f}".rjust(27)
            print("| " + sLineKA.ljust(46) + "|")

    print("+" + "-" * 48 + "+")


def InterestApplication():
    """Calculate and add one month's interest to the account."""
    global fBalanceKA

    if fBalanceKA == 0:
        print("Your balance is 0. No interest will be calculated.")
    else:
        fRateKA = PromptForInput("Enter interest rate: ")
        fMonthlyRateKA = fRateKA / 100 / 12
        fInterestKA = fBalanceKA * fMonthlyRateKA
        fBalanceKA = fBalanceKA + fInterestKA
        lstTransactionsKA.append(("Interest", fInterestKA))
        print(f"Interest applied: $ {fInterestKA:,.2f}! New balance: $ {fBalanceKA:,.2f}")


def ProduceStatement():
    """Write the transaction history and ending balance to a text file."""
    sFileNameKA = "KABankStatements.txt"

    with open(sFileNameKA, "w") as objStatementFileKA:
        objStatementFileKA.write("Kendra Anim - Mini Banking System\n")
        objStatementFileKA.write("Transaction History:\n")
        objStatementFileKA.write("+" + "-" * 48 + "+\n")

        if len(lstTransactionsKA) == 0:
            objStatementFileKA.write("| " + "No transactions recorded.".ljust(46) + "|\n")
        else:
            for sTypeKA, fAmountKA in lstTransactionsKA:
                sLineKA = f"{sTypeKA}:".ljust(18) + f"$ {fAmountKA:,.2f}".rjust(27)
                objStatementFileKA.write("| " + sLineKA.ljust(46) + "|\n")

        objStatementFileKA.write("+" + "-" * 48 + "+\n")
        objStatementFileKA.write(f"Number of transactions: {len(lstTransactionsKA)}\n")
        objStatementFileKA.write(f"Ending Balance: $ {fBalanceKA:,.2f}\n")

    print(f"Statement generated: {sFileNameKA}")


def main():
    """Control the banking system menu."""
    print("Welcome to Kendra Anim's Python Mini Banking System!")

    sOptionKA = ""

    while sOptionKA != "6":
        print("\n1. Deposit Money")
        print("2. Withdraw Money")
        print("3. Check Balance")
        print("4. View Transaction History")
        print("5. Calculate and Apply Interest")
        print("6. Exit")

        sOptionKA = input("Choose an option (1-6): ").strip()

        if sOptionKA == "1":
            Deposit()
        elif sOptionKA == "2":
            Withdraw()
        elif sOptionKA == "3":
            CheckBalance()
        elif sOptionKA == "4":
            TransactionHistory()
        elif sOptionKA == "5":
            InterestApplication()
        elif sOptionKA == "6":
            ProduceStatement()
            print("Thank you for using the banking system. Goodbye!")
        else:
            print("Invalid option. Please choose a number from 1 to 6.")


main()
