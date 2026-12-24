# Module: HUF Tax Assessment Calculator
# Author: BHU B.Com Honours Student
# Project: IncomeTax-Learning-Lab

def compute_huf_tax_liability(huf_business_income, huf_property_income, karth_salary_deduction):
    """
    Computes Net Taxable Income and Tax Liability for an HUF entity.
    """
    gross_huf_income = huf_business_income + huf_property_income
    net_taxable_income = max(0, gross_huf_income - karth_salary_deduction)
    
    # Illustrative tax slab for HUF (same as individual)
    tax = 0
    if net_taxable_income > 250000:
        if net_taxable_income <= 500000:
            tax += (net_taxable_income - 250000) * 0.05
        else:
            tax += 250000 * 0.05
            if net_taxable_income <= 1000000:
                tax += (net_taxable_income - 500000) * 0.20
            else:
                tax += 500000 * 0.20
                tax += (net_taxable_income - 1000000) * 0.30
                
    final_tax = tax * 1.04 # with 4% cess
    return net_taxable_income, final_tax

if __name__ == "__main__":
    print("--- IncomeTax-Learning-Lab ---")
    biz = 800000
    prop = 200000
    salary_ded = 150000
    
    ti, tx = compute_huf_tax_liability(biz, prop, salary_ded)
    print(f"Net Taxable Income of HUF: ₹{ti}")
    print(f"Total Tax Liability (with Cess): ₹{tx}")
