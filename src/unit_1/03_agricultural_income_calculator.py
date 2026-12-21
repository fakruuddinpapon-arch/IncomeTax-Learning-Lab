# Module: Agricultural Income & Partial Integration Calculator
# Author: BHU B.Com Honours Student
# Project: IncomeTax-Learning-Lab

def calculate_partial_integration_tax(non_agri_income, agri_income):
    """
    Computes tax liability using partial integration of agricultural income.
    Simplified tax slab for illustration:
    - Up to 2,50,000: 0%
    - 2,50,000 to 5,00,000: 5%
    - Above 5,000,000: 20% (using simplified rates for teaching)
    """
    def compute_tax(income):
        tax = 0
        if income > 250000:
            if income <= 500000:
                tax += (income - 250000) * 0.05
            else:
                tax += 250000 * 0.05
                tax += (income - 500000) * 0.20
        return tax

    if agri_income <= 5000 or non_agri_income <= 250000:
        return compute_tax(non_agri_income), "Partial integration not applicable."

    # Step 1: Tax on (Non-Agri + Agri)
    tax_a = compute_tax(non_agri_income + agri_income)
    
    # Step 2: Tax on (Exemption Limit 2,50,000 + Agri)
    tax_b = compute_tax(250000 + agri_income)
    
    # Step 3: Net Tax
    net_tax = tax_a - tax_b
    return max(0, net_tax), "Partial integration applied successfully."

if __name__ == "__main__":
    print("--- IncomeTax-Learning-Lab ---")
    non_agri = 600000
    agri = 100000
    tax, msg = calculate_partial_integration_tax(non_agri, agri)
    print(f"Non-Agricultural Income: ₹{non_agri}")
    print(f"Agricultural Income: ₹{agri}")
    print(f"Status: {msg}")
    print(f"Computed Tax Liability: ₹{tax}")
