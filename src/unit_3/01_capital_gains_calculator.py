# Module: Capital Gains Calculator (STCG & LTCG)
# Author: BHU B.Com Honours Student
# Project: IncomeTax-Learning-Lab

def compute_capital_gains(sale_price, cost_of_acquisition, transfer_expenses, is_long_term=False, cii_sale=348, cii_purchase=289, improvement_cost=0, cii_improvement=0):
    """
    Computes Short-Term or Long-Term Capital Gains with indexation support.
    """
    net_sale = sale_price - transfer_expenses
    
    if not is_long_term:
        # Short Term Capital Gain
        total_cost = cost_of_acquisition + improvement_cost
        stcg = net_sale - total_cost
        return max(0, stcg), 0, "STCG"
    else:
        # Long Term Capital Gain with Indexation
        indexed_cost = cost_of_acquisition * (cii_sale / cii_purchase) if cii_purchase > 0 else cost_of_acquisition
        indexed_improvement = improvement_cost * (cii_sale / cii_improvement) if cii_improvement > 0 else 0
        
        total_indexed_cost = indexed_cost + indexed_improvement
        ltcg = net_sale - total_indexed_cost
        return 0, max(0, ltcg), "LTCG"

if __name__ == "__main__":
    print("--- IncomeTax-Learning-Lab ---")
    sale = 5000000
    cost = 2000000
    exp = 50000
    
    stcg, ltcg, mode = compute_capital_gains(sale, cost, exp, is_long_term=True, cii_sale=348, cii_purchase=272)
    print(f"Mode: {mode}")
    print(f"Capital Gain: ₹{ltcg if mode=='LTCG' else stcg}")
