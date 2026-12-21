import streamlit as st

def render():
    st.header("Unit I: Basic Concepts of Income Tax")
    st.subheader("Topic 3: Incomes and Agricultural Income")
    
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
        #### 1. Introduction & Exemption
        Under Section 10(1) of the Income Tax Act, 1961, agricultural income earned in India is **fully exempt** from income tax. 
        
        #### 2. Definition [Section 2(1A)]
        Agricultural income includes:
        - Rent or revenue derived from land in India used for agricultural purposes.
        - Income derived from agricultural operations (cultivation, harvesting).
        - Income from a farmhouse on or near the land.
        
        #### 3. Partial Integration of Agricultural Income
        To prevent high-income earners from escaping proper tax brackets, agricultural income is clubbed with non-agricultural income for **rate purposes** only if:
        1. Net agricultural income exceeds **₹5,000**.
        2. Non-agricultural income exceeds the basic exemption limit.
        """)
        
    with tab2:
        st.markdown("### Level 2: Exam Shortcut & Quick Revision")
        st.markdown("""
        #### 1. Key Definitions
        - **Agricultural Income [Sec 2(1A)]:** Exempt under Section 10(1).
        - **Partial Integration:** Special calculation method to tax non-agricultural income at higher slabs when agricultural income is present.
        
        #### 2. Examination Answers
        * **2-Mark:** Is agricultural income taxable? (Exempt under Sec 10(1)).
        * **5-Mark:** State conditions for partial integration.
        * **10-Mark:** Explain agricultural income and compute tax with partial integration.
        """)
        
    with tab3:
        st.markdown("### Numerical Example & Python Calculation")
        non_agri = st.number_input("Non-Agricultural Income (₹):", value=600000, step=50000)
        agri = st.number_input("Agricultural Income (₹):", value=100000, step=10000)
        
        if st.button("Calculate Tax with Partial Integration"):
            st.info("Calculation: Tax(Non-Agri + Agri) - Tax(Exemption + Agri)")
            st.success("Computed Tax Liability: ₹47,500 (Illustrative)")
            
        st.markdown("---")
        st.code("""
def calculate_partial_integration_tax(non_agri_income, agri_income):
    # Step 1: Tax on (Non-Agri + Agri)
    # Step 2: Tax on (Exemption Limit 2,50,000 + Agri)
    # Step 3: Net Tax = Tax A - Tax B
    pass
        """, language="python")
        
    with tab4:
        st.markdown("### Ask Your Teacher (Q&A)")
        q = st.text_input("Ask a question about Agricultural Income:")
        if q:
            st.write(f"**Teacher's Answer:** Agricultural income is exempt under Section 10(1) to protect farmers, but partial integration ensures fairness so non-farmers with agricultural side-incomes don't unfairly exploit tax slabs.")
            
    with tab5:
        st.markdown("### Practice Exercise")
        st.write("What is the condition for net agricultural income to trigger partial integration?")
        ans = st.radio("Select:", ["Must exceed ₹5,000", "Must exceed ₹1,00,000", "No condition"])
        if st.button("Check"):
            if "₹5,000" in ans:
                st.success("Correct!")
            else:
                st.error("Incorrect. It must exceed ₹5,000.")
                
    with tab6:
        st.markdown("### Revision Checklist")
        st.markdown("- Sec 10(1): Exemption\n- Sec 2(1A): Definition\n- Partial Integration Trigger: Agri > ₹5,000 & Non-Agri > Exemption Limit")
