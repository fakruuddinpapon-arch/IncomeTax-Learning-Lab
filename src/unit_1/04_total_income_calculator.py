# Module: Total Income Computation Calculator
# Author: BHU B.Com Honours Student
# Project: IncomeTax-Learning-Lab

def compute_total_income(salary, house_property, business, capital_gains, other_sources, deductions):
    """
    Computes Gross Total Income (GTI) and Total Income after Chapter VI-A deductions.
    """
    gti = salary + house_property + business + capital_gains + other_sources
    total_income = max(0, gti - deductions)
    return gti, total_income

if __name__ == "__main__":
    print("--- IncomeTax-Learning-Lab ---")
    sal = 600000
    hp = 120000
    bus = 0
    cg = 50000
    os = 25000
    ded = 150000
    
    gti, ti = compute_total_income(sal, hp, bus, cg, os, ded)
    print(f"Gross Total Income (GTI): ₹{gti}")
    print(f"Total Income: ₹{ti}")
