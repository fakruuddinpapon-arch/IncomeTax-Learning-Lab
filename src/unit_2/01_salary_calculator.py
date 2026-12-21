# Module: Salary Income Calculator
# Author: BHU B.Com Honours Student
# Project: IncomeTax-Learning-Lab

def compute_salary_income(basic, da, hra_received, hra_exempt, standard_deduction=50000, professional_tax=2500):
    """
    Computes Net Income from Salary after deductions under Section 16.
    """
    taxable_hra = max(0, hra_received - hra_exempt)
    gross_salary = basic + da + taxable_hra
    
    total_deductions = standard_deduction + professional_tax
    net_salary = max(0, gross_salary - total_deductions)
    
    return gross_salary, total_deductions, net_salary

if __name__ == "__main__":
    print("--- IncomeTax-Learning-Lab ---")
    basic = 600000
    da = 100000
    hra_rec = 120000
    hra_ex = 80000
    
    gross, ded, net = compute_salary_income(basic, da, hra_rec, hra_ex)
    print(f"Gross Salary: ₹{gross}")
    print(f"Total Section 16 Deductions: ₹{ded}")
    print(f"Net Income from Salary: ₹{net}")
