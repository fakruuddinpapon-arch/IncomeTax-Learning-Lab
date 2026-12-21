import streamlit as st

def render():
    st.header("Unit I: Basic Concepts of Income Tax")
    st.subheader("Topic 2: Income, Assessee and Persons")
    
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "📖 Level 1: Complete Understanding", 
        "📝 Level 2: Exam Revision & Notes", 
        "🧮 Numerical & Python", 
        "❓ Ask Teacher", 
        "✍️ Practice Exercise", 
        "🔍 Revision Checklist"
    ])
    
    with tab1:
        st.markdown("### Level 1: Complete Academic Understanding")
        st.markdown("""
        #### 1. Introduction and Legal Framework
        Under the Income Tax Act, 1961, tax imposition rests on three core legal terms: **Income**, **Assessee**, and **Person**. Unless a receipt qualifies as "Income" and belongs to an identifiable "Person" who thereby becomes an "Assessee", income tax cannot be levied.
        
        #### 2. Meaning and Definition of "Income" [Section 2(24)]
        - **Inclusive Definition:** Section 2(24) provides an *inclusive* definition. It covers profits, dividends, capital gains, winnings from lotteries, voluntary contributions, and employee perquisites.
        - **Key Characteristics:** Regularity is not necessary; illegal income is equally taxable; disputed income is taxable in the hands of the recipient in possession.
        
        #### 3. Meaning and Definition of "Person" [Section 2(31)]
        Tax is levied on a "Person", which includes 7 specific categories:
        1. **Individual** (natural human being)
        2. **Hindu Undivided Family (HUF)**
        3. **Company**
        4. **Firm** (including LLPs)
        5. **Association of Persons (AOP) or Body of Individuals (BOI)**
        6. **Local Authority** (Municipalities, Panchayats)
        7. **Artificial Juridical Person (AJP)** (Universities like BHU, deities)
        
        #### 4. Meaning and Definition of "Assessee" [Section 2(7)]
        - Any person by whom any tax, interest, or penalty is payable under the Act. Includes normal assessees, representative/deemed assessees, and assessees-in-default.
        """)
        
    with tab2:
        st.markdown("### Level 2: Exam Shortcut & Quick Revision")
        st.markdown("""
        #### 1. Key Definitions to Memorize
        - **Income [Sec 2(24)]:** Inclusive definition covering economic gains.
        - **Person [Sec 2(31)]:** 7 distinct taxable categories.
        - **Assessee [Sec 2(7)]:** Person liable to pay tax, interest, or penalty.
        
        #### 2. University Examination Answers by Marks
        * **2-Mark Short Question:**
          * *Q:* Define "Assessee".
          * *Answer:* Under Section 2(7), an assessee is any person by whom tax, interest, or penalty is payable under the Income Tax Act, 1961.
        * **5-Mark Short Answer:**
          * *Q:* Explain the 7 categories of "Person" under Section 2(31).
          * *Answer:* Individuals, HUFs, Companies, Firms, AOP/BOI, Local Authorities, and Artificial Juridical Persons.
        * **10-Mark Detailed Essay Question:**
          * *Q:* Discuss the legal concepts of Income, Person, and Assessee as the foundation of Indian Income Tax Law.
        """)
        
    with tab3:
        st.markdown("### Numerical Example & Python Implementation")
        st.write("**Scenario:** Evaluating entity classification and tax assessment status under Section 2(31) and Section 2(7).")
        
        entity = st.selectbox("Select Entity Type:", ["Individual", "HUF", "Company", "Firm", "AOP/BOI", "Local Authority", "AJP"])
        income = st.number_input("Enter Annual Income (₹):", value=500000, step=50000)
        
        if st.button("Evaluate Status"):
            st.success(f"Entity '{entity}' is a recognized **Person** under Section 2(31).")
            if income > 250000:
                st.info("Status: **Assessee** (Liable to Tax)")
            else:
                st.info("Status: **Person** (Below taxable threshold)")
                
        st.markdown("---")
        st.markdown("### Python Code Implementation & Explanation")
        st.code("""
class TaxpayerEntity:
    def __init__(self, name, entity_type, annual_income):
        self.name = name
        self.entity_type = entity_type
        self.annual_income = annual_income

    def classify_person(self):
        valid_types = ["Individual", "HUF", "Company", "Firm", "AOP/BOI", "Local Authority", "AJP"]
        if self.entity_type in valid_types:
            return f"'{self.entity_type}' is a recognized 'Person' under Section 2(31)."
        return "Invalid entity type."

    def compute_status(self):
        return "Assessee" if self.annual_income > 250000 else "Person below threshold"
        """, language="python")
        st.markdown("""
        **Line-by-Line Explanation:**
        1. `class TaxpayerEntity:` Defines a blueprint object for taxpayers.
        2. `__init__`: Constructor method initializing name, entity type, and income.
        3. `classify_person`: Validates entity against Section 2(31) categories.
        4. `compute_status`: Determines whether the person qualifies as an active assessee based on taxable income.
        """)
        
    with tab4:
        st.markdown("### Ask Your Teacher (Q&A)")
        q = st.text_input("Ask a question about Income, Assessee, or Persons:")
        if q:
            st.write(f"**Teacher's Answer:** Great question about '{q}'. Remember that *every assessee is a person*, but *not every person is an assessee* (e.g., someone whose income is below the taxable limit is a person, but not yet an assessee).")
            
    with tab5:
        st.markdown("### Practice Exercise")
        st.write("Is Banaras Hindu University classified as a 'Person' under Section 2(31)?")
        ans = st.radio("Select:", ["Yes, as an Artificial Juridical Person (AJP)", "No, it is not covered", "Only as a Company"])
        if st.button("Submit Answer"):
            if "Artificial Juridical Person" in ans:
                st.success("🎉 Correct! Statutory bodies and universities like BHU are classified as Artificial Juridical Persons (AJPs).")
            else:
                st.error("❌ Incorrect. BHU is recognized as an AJP under Section 2(31).")
                
    with tab6:
        st.markdown("### Revision Checklist")
        st.markdown("""
        - Income $\rightarrow$ Sec 2(24) (Inclusive definition)
        - Person $\rightarrow$ Sec 2(31) (7 Categories)
        - Assessee $\rightarrow$ Sec 2(7) (Tax payable)
        """)
