# Module: Old vs New Tax Regime Comparison Calculator
# Author: BHU B.Com Honours Student
# Project: IncomeTax-Learning-Lab

def compute_tax_liability(total_income_old, total_income_new):
    """
    Computes tax liability under Old Tax Regime and New Tax Regime (Sec 115BAC).
    Simplified illustrative slabs for education:
    - Old Regime Slabs: Up to 2.5L (0%), 2.5L-5L (5%), 5L-10L (20%), Above 10L (30%)
    - New Regime Slabs: Up to 3L (0%), 3L-7L (5% with 87A rebate), 7L-10L (10%), etc.
    """
    def tax_old(income):
        tax = 0
        if income > 250000:
            if income <= 500000:
                tax += (income - 250000) * 0.05
            else:
                tax += 250000 * 0.05
                if income <= 1000000:
                    tax += (income - 500000) * 0.20
                else:
                    tax += 500000 * 0.20
                    tax += (income - 1000000) * 0.30
        # Rebate 87A for old regime if income <= 5L
        if income <= 500000:
            tax = max(0, tax - 12500)
        return tax

    def tax_new(income):
        tax = 0
        if income > 300000:
            if income <= 700000:
                tax += (income - 300000) * 0.05
            else:
                tax += 400000 * 0.05
                if income <= 1000000:
                    tax += (income - 700000) * 0.10
                else:
                    tax += 300000 * 0.10
                    tax += (income - 1000000) * 0.20
        # Rebate 87A for new regime if income <= 7L
        if income <= 700000:
            tax = 0
        return tax

    t_old = tax_old(total_income_old)
    cess_old = t_old * 0.04
    final_old = t_old + cess_old

    t_new = tax_new(total_income_new)
    cess_new = t_new * 0.04
    final_new = t_new + cess_new

    return final_old, final_new

if __name__ == "__main__":
    print("--- IncomeTax-Learning-Lab ---")
    old_inc = 800000
    new_inc = 900000
    fo, fn = compute_tax_liability(old_inc, new_inc)
    print(f"Tax under Old Regime (Income ₹{old_inc}): ₹{fo}")
    print(f"Tax under New Regime (Income ₹{new_inc}): ₹{fn}")
