# Module: Income from Other Sources Calculator
# Author: BHU B.Com Honours Student
# Project: IncomeTax-Learning-Lab

def compute_income_from_other_sources(dividend, bank_interest, lottery_winnings, casual_income, gifts_received):
    """
    Computes total taxable Income from Other Sources.
    Gifts exceeding 50,000 without consideration are fully taxable.
    Lottery and casual winnings are taxable at flat special rates.
    """
    taxable_gifts = gifts_received if gifts_received > 50000 else 0
    
    total_other_sources = dividend + bank_interest + lottery_winnings + casual_income + taxable_gifts
    
    return {
        "Dividend Income": dividend,
        "Bank Interest": bank_interest,
        "Lottery Winnings": lottery_winnings,
        "Casual Income": casual_income,
        "Taxable Gifts (>₹50k)": taxable_gifts,
        "Total Income from Other Sources": total_other_sources
    }

if __name__ == "__main__":
    print("--- IncomeTax-Learning-Lab ---")
    res = compute_income_from_other_sources(
        dividend=25000,
        bank_interest=15000,
        lottery_winnings=100000,
        casual_income=10000,
        gifts_received=75000
    )
    for k, v in res.items():
        print(f"{k}: ₹{v}")
