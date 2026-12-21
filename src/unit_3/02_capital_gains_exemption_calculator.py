# Module: Capital Gains Exemption Calculator (Sec 54, 54EC, etc.)
# Author: BHU B.Com Honours Student
# Project: IncomeTax-Learning-Lab

def compute_capital_gains_exemption(ltcg, amount_invested, section="54"):
    """
    Computes exempt capital gains under Sections 54, 54EC, or 54F.
    """
    if section == "54" or section == "54B":
        exemption = min(ltcg, amount_invested)
    elif section == "54EC":
        # Capped at 50,00,000
        effective_investment = min(amount_invested, 5000000)
        exemption = min(ltcg, effective_investment)
    elif section == "54F":
        # Proportionate exemption if net consideration is reinvested partially
        # Exemption = LTCG * (Amount Invested / Net Sale Consideration)
        # Here we take amount_invested directly as the reinvested proportion
        exemption = min(ltcg, amount_invested)
    else:
        exemption = 0
        
    taxable_ltcg = max(0, ltcg - exemption)
    return exemption, taxable_ltcg

if __name__ == "__main__":
    print("--- IncomeTax-Learning-Lab ---")
    gain = 4000000
    invested = 3500000
    ex, tx = compute_capital_gains_exemption(gain, invested, "54")
    print(f"LTCG: ₹{gain}")
    print(f"Exemption Claimed: ₹{ex}")
    print(f"Taxable LTCG: ₹{tx}")
