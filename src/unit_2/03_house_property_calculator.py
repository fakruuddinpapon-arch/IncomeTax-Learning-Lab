# Module: House Property Income Calculator
# Author: BHU B.Com Honours Student
# Project: IncomeTax-Learning-Lab

def compute_house_property_income(municipal_val, fair_rent, standard_rent, actual_rent, municipal_taxes_paid, interest_on_loan, property_type="Let-Out"):
    """
    Computes Income from House Property for Let-Out or Self-Occupied properties.
    """
    if property_type == "Self-Occupied":
        gav = 0
        nav = 0
        std_deduction = 0
        # SOP interest capped at 2,00,000
        allowed_interest = min(200000, interest_on_loan)
        income_hp = -(allowed_interest)
        return {"GAV": gav, "NAV": nav, "Standard Deduction": std_deduction, "Interest": allowed_interest, "Income from HP": income_hp}

    # Let-Out Property Calculation
    expected_rent = min(max(municipal_val, fair_rent), standard_rent) if standard_rent > 0 else max(municipal_val, fair_rent)
    gav = max(expected_rent, actual_rent)
    
    nav = max(0, gav - municipal_taxes_paid)
    
    std_deduction = 0.30 * nav
    allowed_interest = interest_on_loan  # Full interest for LOP
    
    income_hp = nav - std_deduction - allowed_interest
    
    return {
        "Expected Rent": expected_rent,
        "GAV": gav,
        "NAV": nav,
        "Standard Deduction (30%)": std_deduction,
        "Interest [Sec 24(b)]": allowed_interest,
        "Income from HP": income_hp
    }

if __name__ == "__main__":
    print("--- IncomeTax-Learning-Lab ---")
    res = compute_house_property_income(
        municipal_val=150000,
        fair_rent=160000,
        standard_rent=155000,
        actual_rent=180000,
        municipal_taxes_paid=10000,
        interest_on_loan=40000,
        property_type="Let-Out"
    )
    for k, v in res.items():
        print(f"{k}: ₹{v}")
