# Module: Previous Year and Assessment Year Calculator
# Author: BHU B.Com Honours Student
# Project: IncomeTax-Learning-Lab

def get_assessment_year(previous_year_start):
    """
    Function to determine the Assessment Year given the starting year of the Previous Year.
    Example: 2025 -> Previous Year: 2025-26, Assessment Year: 2026-27
    """
    py_end = previous_year_start + 1
    ay_start = py_end
    ay_end = ay_start + 1
    
    py_str = f"{previous_year_start}-{str(py_end)[-2:]}"
    ay_str = f"{ay_start}-{str(ay_end)[-2:]}"
    
    return py_str, ay_str

if __name__ == "__main__":
    print("--- IncomeTax-Learning-Lab ---")
    print("Topic: Previous Year & Assessment Year Calculator\n")
    
    # Test case: Mr. Rajesh earning income in 2025-26
    start_yr = 2025
    py, ay = get_assessment_year(start_yr)
    
    print(f"Earning Year (Previous Year): {py}")
    print(f"Taxation Year (Assessment Year): {ay}")
