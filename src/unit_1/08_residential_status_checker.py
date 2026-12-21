# Module: Residential Status & Tax Incidence Checker
# Author: BHU B.Com Honours Student
# Project: IncomeTax-Learning-Lab

def determine_residential_status(days_in_india, days_prev_4_years):
    """
    Determines basic residential status based on Section 6(1) physical stay.
    """
    if days_in_india >= 182:
        return "Resident (Meets 182-day basic condition)"
    elif days_in_india >= 60 and days_prev_4_years >= 365:
        return "Resident (Meets 60-day + 365-day conditions)"
    else:
        return "Non-Resident (NR)"

def compute_tax_incidence(status, indian_income, foreign_income):
    """
    Computes taxable income based on residential status under Section 5.
    """
    if "Resident" in status:
        # Assuming ROR for general illustration
        return indian_income + foreign_income, "Taxable on Global Income"
    else:
        return indian_income, "Taxable ONLY on Indian Income"

if __name__ == "__main__":
    print("--- IncomeTax-Learning-Lab ---")
    status = determine_residential_status(190, 1000)
    print(f"Status: {status}")
    taxable, note = compute_tax_incidence(status, 500000, 200000)
    print(f"Taxable Income: ₹{taxable} ({note})")
