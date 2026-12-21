# Module: HRA Exemption Calculator
# Author: BHU B.Com Honours Student
# Project: IncomeTax-Learning-Lab

def calculate_hra_exemption(hra_received, rent_paid, salary, is_metro=True):
    """
    Computes HRA exemption under Section 10(13A).
    Rule: Least of the following:
    1. Actual HRA received
    2. Rent paid minus 10% of salary
    3. 50% of salary (Metro) or 40% of salary (Non-Metro)
    """
    c1 = hra_received
    c2 = max(0, rent_paid - (0.10 * salary))
    c3 = (0.50 * salary) if is_metro else (0.40 * salary)
    
    exempt_hra = min(c1, c2, c3)
    taxable_hra = max(0, hra_received - exempt_hra)
    
    return exempt_hra, taxable_hra

if __name__ == "__main__":
    print("--- IncomeTax-Learning-Lab ---")
    hra = 120000
    rent = 150000
    sal = 400000
    
    ex, tx = calculate_hra_exemption(hra, rent, sal, is_metro=True)
    print(f"HRA Received: ₹{hra}")
    print(f"Exempt HRA (Sec 10(13A)): ₹{ex}")
    print(f"Taxable HRA: ₹{tx}")
