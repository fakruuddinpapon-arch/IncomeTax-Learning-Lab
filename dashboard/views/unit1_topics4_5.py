import streamlit as st

def render():
    st.header("Unit I: Basic Concepts of Income Tax")
    st.subheader("Topic 4 & 5: Computation of Total Income & Exempted Incomes")
    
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
        #### 1. Five Heads of Income (Topic 4)
        All taxable income in India is classified under five heads:
        1. Income from Salary
        2. Income from House Property
        3. Profits and Gains of Business or Profession
        4. Capital Gains
        5. Income from Other Sources
        
        - **Gross Total Income (GTI):** Sum of incomes under all 5 heads after loss set-offs.
        - **Total Income:** GTI minus Chapter VI-A deductions ($80C$ to $80U$).
        
        #### 2. Exempted Incomes [Section 10] (Topic 5)
        Incomes expressly excluded from taxation (e.g., Agricultural Income Sec 10(1), Life Insurance proceeds Sec 10(10D), PF withdrawals). They do not enter GTI at all.
        """)
        
    with tab2:
        st.markdown("### Level 2: Exam Shortcut & Quick Revision")
        st.markdown("""
        #### Key Formulas
        - $\text{GTI} = \sum(\text{5 Heads})$
        - $\text{Total Income} = \text{GTI} - \text{Chapter VI-A}$
        
        #### Exam Answers
        - **2-Mark:** Define Gross Total Income. (Sum of all 5 heads of income).
        - **5-Mark:** List the 5 heads of income.
        """)
        
    with tab3:
        st.markdown("### Numerical Calculator & Python")
        sal = st.number_input("Salary Income (₹):", value=600000, step=50000)
        hp = st.number_input("House Property Income (₹):", value=120000, step=10000)
        cg = st.number_input("Capital Gains (₹):", value=50000, step=10000)
        os = st.number_input("Other Sources (₹):", value=25000, step=5000)
        ded = st.number_input("Chapter VI-A Deductions (₹):", value=150000, step=10000)
        
        if st.button("Compute Total Income"):
            gti = sal + hp + cg + os
            ti = max(0, gti - ded)
            st.success(f"**Gross Total Income (GTI):** ₹{gti:,}\n\n**Total Income:** ₹{ti:,}")
            
        st.markdown("---")
        st.code("""
def compute_total_income(salary, house_property, business, capital_gains, other_sources, deductions):
    gti = salary + house_property + business + capital_gains + other_sources
    total_income = max(0, gti - deductions)
    return gti, total_income
        """, language="python")
        
    with tab4:
        st.markdown("### Ask Your Teacher (Q&A)")
        q = st.text_input("Ask a question about Total Income or Exemptions:")
        if q:
            st.write(f"**Teacher's Answer:** Great question! Remember that *Exempted Income* never enters your computation (it's 100% tax-free), whereas *Deductions* are subtracted from your Gross Total Income.")
            
    with tab5:
        st.markdown("### Practice Exercise")
        st.write("If GTI is ₹8,00,000 and Chapter VI-A deductions amount to ₹1,50,000, what is the Total Income?")
        ans = st.radio("Select:", ["₹8,00,000", "₹6,50,000", "₹9,50,000"])
        if st.button("Check Answer"):
            if "₹6,50,000" in ans:
                st.success("🎉 Correct! GTI ($8,00,000$) - Deductions ($1,50,000$) = $₹6,50,000$.")
            else:
                st.error("❌ Incorrect. Total Income is GTI minus Deductions.")
                
    with tab6:
        st.markdown("### Revision Checklist")
        st.markdown("- 5 Heads of Income\n- GTI Formula\n- Section 10 Exemptions")
