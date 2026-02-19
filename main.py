def get_principal():
    while True:
        try:
            p = float(input("Enter Loan Amount: "))
            if p <= 0:
                print("Error: Principal must be greater than 0")
            else:
                return p
        except:
            print("Error: Enter only numbers or decimal values")
def get_interest():
    while True:
        try:
            r = float(input("Enter Annual Interest Rate (%): "))
            if r <= 0 or r >= 100:
                print("Error: Interest rate should be between 0 and 100")
            else:
                return r
        except:
            print("Error: Enter intrest rate upto 100")
def get_time():
    while True:
        choice = input("Enter time in (Y)ears or (M)onths: ").upper()
        if choice == 'Y':
            while True:
                value = input("Enter number of years: ")
                if not value.isdigit():
                    print("Error: Letters, alphabets and special characters are not allowed")
                    continue
                years = int(value)
                if years <= 0:
                    print("Error: Years must be at least 1")
                else:
                    return years * 12
        elif choice == 'M':
            while True:
                value = input("Enter number of months: ")
                if not value.isdigit():
                    print("Error: Letters, alphabets and special characters are not allowed")
                    continue
                months = int(value)
                if months <= 0:
                    print("Error: Months must be at least 1")
                else:
                    return months
        else:
            print("Error: Please enter only Y or M")
principal = get_principal()
annual_rate = get_interest()
months = get_time()
monthly_rate = annual_rate / (12 * 100)
emi = (principal * monthly_rate * (1 + monthly_rate) ** months) / ((1 + monthly_rate) ** months - 1)
print("\n------ EMI Details ------")
print("Monthly EMI:", round(emi, 2))
print("Total Payment:", round(emi * months, 2))
print("Total Interest:", round((emi * months) - principal, 2))
