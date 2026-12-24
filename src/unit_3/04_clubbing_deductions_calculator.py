# Module: Clubbing & Chapter VI-A Deductions Calculator
# Author: BHU B.Com Honours Student
# Project: IncomeTax-Learning-Lab

def compute_total_income_with_deductions(gti, sec_80c, sec_80d, sec_80g, sec_80tt):
    """
    Computes Net Total Income after capping Chapter VI-A deductions.
    - 80C capped at 1,50,000
    - 80D capped at 50,000
    - 80TTA capped at 10,000
    """
    ded_80c = min(sec_80c, 150000)
    ded_80d = min(sec_80d, 50000)
    ded_80g = sec_80g  # subject to GTI limits in practice
    ded_80tt = min(sec_80tt, 10000)
    
    total_deductions = ded_80c + ded_80d + ded_80g + ded_80tt
    total_income = max(0, gti - total_deductions)
    
    return total_deductions, total_income

if __name__ == "__main__":
    print("--- IncomeTax-Learning-Lab ---")
    gti = 1000000
    d80c = 200000
    d80d = 30000
    d80g = 10000
    d80tt = 12000
    
    ded, ti = compute_total_income_with_deductions(gti, d80c, d80d, d80g, d80tt)
    print(f"Gross Total Income: ₹{gti}")
    print(f"Allowable Chapter VI-A Deductions: ₹{ded}")
    print(f"Total Taxable Income: ₹{ti}")
