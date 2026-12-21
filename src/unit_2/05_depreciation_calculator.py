# Module: Depreciation Allowance Calculator (Section 32)
# Author: BHU B.Com Honours Student
# Project: IncomeTax-Learning-Lab

def compute_block_depreciation(opening_wdv, acquisitions_more_than_180_days, acquisitions_less_than_180_days, sales_proceeds, depreciation_rate):
    """
    Computes WDV and depreciation for a Block of Assets under Section 32.
    """
    # Step 1: Net WDV before depreciation
    base_wdv = opening_wdv + acquisitions_more_than_180_days + acquisitions_less_than_180_days - sales_proceeds
    base_wdv = max(0, base_wdv)
    
    # Step 2: Calculate depreciation
    # Assets acquired < 180 days get 50% of the normal rate
    dep_on_new_short = acquisitions_less_than_180_days * (depreciation_rate / 100.0) * 0.50
    
    # Remaining base gets full rate
    remaining_base = max(0, base_wdv - acquisitions_less_than_180_days)
    dep_on_remaining = remaining_base * (depreciation_rate / 100.0)
    
    total_depreciation = dep_on_remaining + dep_on_new_short
    closing_wdv = base_wdv - total_depreciation
    
    return base_wdv, total_depreciation, closing_wdv

if __name__ == "__main__":
    print("--- IncomeTax-Learning-Lab ---")
    op = 1000000
    acq_full = 300000
    acq_half = 200000
    sold = 50000
    rate = 15.0  # Plant & Machinery rate
    
    base, dep, closing = compute_block_depreciation(op, acq_full, acq_half, sold, rate)
    print(f"Base WDV for Depreciation: ₹{base}")
    print(f"Total Depreciation Allowed: ₹{dep}")
    print(f"Closing WDV: ₹{closing}")
