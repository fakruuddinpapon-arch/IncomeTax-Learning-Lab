# Module: Advance Tax Installment Calculator
# Author: BHU B.Com Honours Student
# Project: IncomeTax-Learning-Lab

def compute_advance_tax_installments(total_tax_liability):
    """
    Computes statutory advance tax installment due dates and minimum cumulative amounts.
    """
    if total_tax_liability < 10000:
        return "Advance tax not applicable (Liability < ₹10,000)"
        
    installments = {
        "By June 15 (15%)": total_tax_liability * 0.15,
        "By September 15 (45%)": total_tax_liability * 0.45,
        "By December 15 (75%)": total_tax_liability * 0.75,
        "By March 15 (100%)": total_tax_liability * 1.00
    }
    return installments

if __name__ == "__main__":
    print("--- IncomeTax-Learning-Lab ---")
    tax_liability = 120000
    schedule = compute_advance_tax_installments(tax_liability)
    print(f"Total Tax Liability: ₹{tax_liability}")
    for k, v in schedule.items():
        print(f"{k}: ₹{v}")
