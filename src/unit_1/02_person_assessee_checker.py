# Module: Income, Assessee and Persons Checker
# Author: BHU B.Com Honours Student
# Project: IncomeTax-Learning-Lab

class TaxpayerEntity:
    def __init__(self, name, entity_type, annual_income):
        self.name = name
        self.entity_type = entity_type  # Individual, HUF, Company, Firm, etc.
        self.annual_income = annual_income

    def classify_person(self):
        valid_types = ["Individual", "HUF", "Company", "Firm", "AOP/BOI", "Local Authority", "AJP"]
        if self.entity_type in valid_types:
            return f"'{self.entity_type}' is a recognized 'Person' under Section 2(31)."
        else:
            return "Invalid entity type under Section 2(31)."

    def compute_status(self):
        if self.annual_income > 250000: # Basic exemption threshold example
            status = "Assessee (Liable to Tax)"
        else:
            status = "Person (Below taxable threshold / Nil tax liability)"
        return status

if __name__ == "__main__":
    print("--- IncomeTax-Learning-Lab ---")
    print("Topic: Income, Assessee and Persons Verification\n")
    
    # Test case 1: Individual taxpayer
    taxpayer1 = TaxpayerEntity("Mr. Ramesh", "Individual", 800000)
    print(f"Taxpayer: {taxpayer1.name}")
    print(taxpayer1.classify_person())
    print(f"Status: {taxpayer1.compute_status()}\n")
    
    # Test case 2: Firm taxpayer
    taxpayer2 = TaxpayerEntity("ABC Associates", "Firm", 1500000)
    print(f"Taxpayer: {taxpayer2.name}")
    print(taxpayer2.classify_person())
    print(f"Status: {taxpayer2.compute_status()}")
