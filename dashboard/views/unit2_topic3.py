import streamlit as st

def render():
    st.header("Unit II: Income from Salary and House Property")
    st.subheader("Topic 3: Income from House Property & Computations")
    
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "📖 Level 1: Complete Understanding", 
        "📝 Level 2: Exam Revision & Notes", 
        "🧮 House Property Calculator", 
        "❓ Ask Professor", 
        "✍️ Practice Exercise", 
        "🔍 Revision Checklist"
    ])
    
    with tab1:
        st.markdown("### Level 1: Complete Academic Understanding")
        st.markdown("""
        #### 1. Chargeability [Section 22]
        Welcome scholar. Income from House Property is taxed based on the **Annual Value** of property consisting of buildings and land appurtenant thereto, owned by the assessee.
        
        #### 2. Three Conditions for Chargeability:
        1. Property must consist of buildings and land.
        2. Assessee must be the owner.
        3. Property must not be used by owner for their own business/profession.
        
        #### 3. Computation Steps (Let-Out Property):
        - **Step 1 (Expected Rent):** $\max(\text{Municipal Valuation}, \text{Fair Rent})$ subject to $\max(\text{Standard Rent})$.
        - **Step 2 (GAV):** $\max(\text{Expected Rent}, \text{Actual Rent})$.
        - **Step 3 (NAV):** $\text{GAV} - \text{Municipal Taxes Paid by Owner}$.
        - **Step 4 (Income from HP):** $\text{NAV} - \text{30\% Standard Deduction} - \text{Interest on Loan [Sec 24(b)]}$.
        """)
        
    with tab2:
        st.markdown("### Level 2: Exam Shortcut & Quick Revision")
        st.markdown("""
        #### Key Formulas
        - $\text{NAV} = \text{GAV} - \text{Municipal Taxes}$
        - $\text{Income from HP} = \text{NAV} - 30\% \text{ (NAV)} - \text{Interest [Sec 24(b)]}$
        - **Self-Occupied Property (SOP):** GAV is Nil; max interest deduction is ₹2,00,000.
        
        #### University Questions
        - **2-Mark:** Municipal taxes paid by tenant are not deductible. Only owner-paid taxes are allowed.
        - **5-Mark:** Explain Deemed Let-Out Property under Section 23(4).
        """)
        
    with tab3:
        st.markdown("### Interactive House Property Calculator & Python")
        prop_type = st.selectbox("Select Property Type:", ["Let-Out Property", "Self-Occupied Property"])
        
        if prop_type == "Let-Out Property":
            mv = st.number_input("Municipal Valuation (₹):", value=150000, step=10000)
            fr = st.number_input("Fair Rent (₹):", value=160000, step=10000)
            sr = st.number_input("Standard Rent (₹):", value=155000, step=10000)
            ar = st.number_input("Actual Rent Received/Receivable (₹):", value=180000, step=10000)
            mt = st.number_input("Municipal Taxes Paid by Owner (₹):", value=10000, step=2000)
            loan_int = st.number_input("Interest on Borrowed Capital [Sec 24(b)] (₹):", value=40000, step=5000)
            
            if st.button("Compute Let-Out House Property Income"):
                expected_rent = min(max(mv, fr), sr) if sr > 0 else max(mv, fr)
                gav = max(expected_rent, ar)
                nav = max(0, gav - mt)
                std_ded = 0.30 * nav
                income_hp = nav - std_ded - loan_int
                
                st.success(f"""
                - **Expected Rent:** ₹{expected_rent:,.2f}
                - **Gross Annual Value (GAV):** ₹{gav:,.2f}
                - **Net Annual Value (NAV):** ₹{nav:,.2f}
                - **Standard Deduction (30%):** ₹{std_ded:,.2f}
                - **Interest [Sec 24(b)]:** ₹{loan_int:,.2f}
                - **Income from House Property:** **₹{income_hp:,.2f}**
                """)
        else:
            loan_int_sop = st.number_input("Interest on Housing Loan for SOP [Sec 24(b)] (₹):", value=250000, step=10000)
            if st.button("Compute Self-Occupied Property Income"):
                allowed_interest = min(200000, loan_int_sop)
                st.success(f"""
                - **Gross Annual Value (GAV):** ₹0
                - **Net Annual Value (NAV):** ₹0
                - **Interest Deduction [Sec 24(b)] (Capped at ₹2,00,000):** ₹{allowed_interest:,.2f}
                - **Income from House Property (Loss):** **-₹{allowed_interest:,.2f}**
                """)
                
        st.markdown("---")
        st.code("""
# Let-Out Property Computation Logic
expected_rent = min(max(municipal_val, fair_rent), standard_rent)
gav = max(expected_rent, actual_rent)
nav = gav - municipal_taxes_paid
std_deduction = 0.30 * nav
income_hp = nav - std_deduction - interest_on_loan
        """, language="python")
        
    with tab4:
        st.markdown("### Ask Your Professor (Q&A)")
        q = st.text_input("Ask Professor about House Property:")
        if q:
            st.write(f"**Professor's Response:** Splendid inquiry regarding '{q}'. Always remember that the statutory 30% standard deduction under Section 24(a) is mandatory—even if the owner spent nothing on repairs or maintenance during the year!")
            
    with tab5:
        st.markdown("### Practice Exercise")
        st.write("If Net Annual Value (NAV) is ₹2,00,000, what is the amount of Standard Deduction under Section 24(a)?")
        ans = st.radio("Select:", ["₹60,000", "₹50,000", "₹2,00,000"])
        if st.button("Check Answer"):
            if "₹60,000" in ans:
                st.success("🎉 Excellent! 30% of ₹2,00,000 = ₹60,000.")
            else:
                st.error("❌ Incorrect. Standard deduction for house property is exactly 30% of NAV.")
                
    with tab6:
        st.markdown("### Revision Checklist")
        st.markdown("- Sec 22: Chargeability\n- GAV $\rightarrow$ NAV $\rightarrow$ 30% Std Deduction $\rightarrow$ Sec 24(b) Interest\n- SOP Interest cap: ₹2,00,000")
