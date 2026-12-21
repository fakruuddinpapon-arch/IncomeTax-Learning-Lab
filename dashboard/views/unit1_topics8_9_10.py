import streamlit as st

def render():
    st.header("Unit I: Basic Concepts of Income Tax")
    st.subheader("Topics 8, 9 & 10: Residential Status, Incidence of Taxation & Tax-Free Incomes")
    
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "📖 Level 1: Complete Understanding", 
        "📝 Level 2: Exam Revision & Notes", 
        "🧮 Residential Status Checker", 
        "❓ Ask Teacher", 
        "✍️ Practice Exercise", 
        "🔍 Revision Checklist"
    ])
    
    with tab1:
        st.markdown("### Level 1: Complete Academic Understanding")
        st.markdown("""
        #### 1. Residential Status [Section 6] (Topic 8)
        Tax liability in India depends on **residential status**, not citizenship. 
        - **Basic Conditions [Sec 6(1)]:** 
          1. Stay in India for **182 days or more** in the previous year, OR
          2. Stay for **60 days or more** in the previous year **and** **365 days or more** in the 4 preceding previous years.
        
        #### 2. Incidence of Taxation [Section 5] (Topic 9)
        - **ROR (Resident & Ordinarily Resident):** Taxable on Global Income (Indian + Foreign).
        - **RNOR (Resident but Not Ordinarily Resident):** Taxable on Indian Income + Foreign income from business controlled from India.
        - **NR (Non-Resident):** Taxable **only** on Indian-earned or Indian-received income.
        """)
        
    with tab2:
        st.markdown("### Level 2: Exam Shortcut & Quick Revision")
        st.markdown("""
        #### Exam Answers
        - **2-Mark:** Citizenship vs. Residential Status (Citizenship is irrelevant; physical stay determines status).
        - **5-Mark:** State basic conditions under Section 6(1).
        - **10-Mark:** Explain ROR, RNOR, and NR tax incidence under Section 5 with case illustrations.
        """)
        
    with tab3:
        st.markdown("### Interactive Residential Status & Tax Incidence Checker")
        days = st.number_input("Days spent in India during Previous Year:", value=190, step=1)
        days_prev = st.number_input("Total days spent in India in preceding 4 years:", value=800, step=10)
        indian_inc = st.number_input("Indian Income (₹):", value=600000, step=50000)
        foreign_inc = st.number_input("Foreign Income (₹):", value=200000, step=50000)
        
        if st.button("Evaluate Status & Incidence"):
            if days >= 182 or (days >= 60 and days_prev >= 365):
                status = "Resident (ROR)"
                taxable = indian_inc + foreign_inc
                st.success(f"Status: **{status}**\n\nTaxable Global Income: ₹{taxable:,} (Taxable on Indian + Foreign Income)")
            else:
                status = "Non-Resident (NR)"
                taxable = indian_inc
                st.warning(f"Status: **{status}**\n\nTaxable Income: ₹{taxable:,} (Taxable **only** on Indian Income)")
                
        st.markdown("---")
        st.code("""
def determine_residential_status(days_in_india, days_prev_4_years):
    if days_in_india >= 182:
        return "Resident"
    elif days_in_india >= 60 and days_prev_4_years >= 365:
        return "Resident"
    return "Non-Resident"
        """, language="python")
        
    with tab4:
        st.markdown("### Ask Your Teacher (Q&A)")
        q = st.text_input("Ask about Residential Status:")
        if q:
            st.write(f"**Teacher's Answer:** Remember that a Non-Resident is taxed *only* on income received or accruing in India. Foreign-earned income is completely safe from Indian taxation for an NR!")
            
    with tab5:
        st.markdown("### Practice Exercise")
        st.write("If an American citizen stays in India for 150 days during the financial year and has never visited India before, what is their residential status?")
        ans = st.radio("Select:", ["Resident", "Non-Resident", "Ordinarily Resident"])
        if st.button("Check Answer"):
            if "Non-Resident" in ans:
                st.success("🎉 Correct! Stay is less than 182 days and he fails the 60+365 rule because he has no prior stay.")
            else:
                st.error("❌ Incorrect. He fails both basic conditions under Section 6(1).")
                
    with tab6:
        st.markdown("### Revision Checklist")
        st.markdown("- Sec 6(1): 182 days or 60 + 365 days\n- Sec 5: Incidence of taxation\n- NR = India income only\n- ROR = Global income")
