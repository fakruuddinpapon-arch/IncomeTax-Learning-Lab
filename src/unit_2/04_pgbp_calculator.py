# Module: PGBP & Presumptive Taxation Calculator
# Author: BHU B.Com Honours Student
# Project: IncomeTax-Learning-Lab

def compute_presumptive_income(turnover_or_receipts, sector="Business", cash_ratio_percentage=10.0):
    """
    Computes taxable income under Presumptive Taxation (Sec 44AD or Sec 44ADA).
    """
    if sector == "Business (Sec 44AD)":
        # 6% for digital/bank, 8% for cash transactions
        # If cash exceeds 5%, 8% applies to total or cash component
        rate = 0.08 if cash_ratio_percentage > 5.0 else 0.06
        deemed_profit = turnover_or_receipts * rate
        return rate * 100, deemed_profit
    elif sector == "Profession (Sec 44ADA)":
        rate = 0.50
        deemed_profit = turnover_or_receipts * rate
        return rate * 100, deemed_profit
    return 0, 0

if __name__ == "__main__":
    print("--- IncomeTax-Learning-Lab ---")
    turnover = 5000000
    rate, profit = compute_presumptive_income(turnover, "Business (Sec 44AD)", cash_ratio_percentage=2.0)
    print(f"Turnover: ₹{turnover}")
    print(f"Deemed Profit Rate: {rate}%")
    print(f"Taxable PGBP Income: ₹{profit}")
