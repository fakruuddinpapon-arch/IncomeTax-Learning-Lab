import streamlit as st

def render():
    st.header("Unit II: Income from Salary and House Property")
    st.subheader("Topic 4: Profits & Gains of Business or Profession (PGBP) & Presumptive Taxation")
    
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "📖 Level 1: Complete Understanding", 
        "📝 Level 2: Exam Revision & Notes", 
        "🧮 Presumptive Tax Calculator", 
        "❓ Ask Professor", 
        "✍️ Practice Exercise", 
        "🔍 Revision Checklist"
    ])
    
    with tab1:
        st.markdown("### Level 1: Complete Academic Understanding")
        st.markdown("""
        #### 1. Chargeability [Section 28]
        PGBP covers profits from any trade, commerce, manufacture, or professional vocation carried on during the previous year.
        
        #### 2. Presumptive Taxation Schemes
        To minimize compliance burden for small taxpayers:
        - **Section 44AD (Business):** For turnover up to ₹3 crores (if cash <= 5%). Deemed profit is **6%** (digital) or **8%** (cash).
        - **Section 44ADA (Profession):** For gross receipts up to ₹75 lakhs. Deemed profit is **50%**.
        """)
        
    with tab2:
        st.markdown("### Level 2: Exam Shortcut & Quick Revision")
        st.markdown("""
        #### Key Formulas
        - **Sec 44AD:** $6\%$ (digital) or $8\%$ (cash) of turnover.
        - **Sec 44ADA:** $50\%$ of gross professional receipts.
        
        #### University Questions
        - **2-Mark:** Is income tax paid deductible under PGBP? (No, explicitly disallowed under Sec 40(a)).
        - **5-Mark:** Explain Section 44AD presumptive taxation.
        """)
        
    with tab3:
        st.markdown("### Interactive Presumptive Tax Calculator & Python")
        sector = st.selectbox("Select Assessee Category:", ["Business (Sec 44AD)", "Profession (Sec 44ADA)"])
        
        if sector == "Business (Sec 44AD)":
            turnover = st.number_input("Total Annual Turnover / Gross Receipts (₹):", value=5000000, step=100000)
            cash_pct = st.slider("Percentage of Cash Receipts (%):", min_value=0.0, max_value=100.0, value=3.0)
            
            if st.button("Calculate Presumptive Profit"):
                rate = 8.0 if cash_pct > 5.0 else 6.0
                profit = turnover * (rate / 100.0)
                st.success(f"""
                - **Turnover:** ₹{turnover:仲間:,.2f} if turnover > 0 else 0
                - **Applicable Deemed Profit Rate:** {rate}% (Cash ratio: {cash_pct}%)
                - **Taxable PGBP Income:** **₹{profit:,.2f}**
                """)
        else:
            receipts = st.number_input("Gross Professional Receipts (₹):", value=3000000, step=100000)
            if st.button("Calculate Professional Presumptive Profit"):
                profit = receipts * 0.50
                st.success(f"""
                - **Gross Receipts:** ₹{receipts:,.2f}
                - **Applicable Rate (Sec 44ADA):** 50%
                - **Taxable PGBP Income:** **₹{profit:,.2f}**
                """)
                
        st.markdown("---")
        st.code("""
# Presumptive Taxation Logic (Sec 44AD)
rate = 0.08 if cash_ratio > 5.0 else 0.06
deemed_profit = turnover * rate
        """, language="python")
        
    with tab4:
        st.markdown("### Ask Your Professor (Q&A)")
        q = st.text_input("Ask Professor about PGBP:")
        if q:
            st.write(f"**Professor's Response:** Splendid question! Under presumptive taxation (Sec 44AD/ADA), taxpayers are relieved from maintaining rigorous books of account and getting tax audits done, provided they declare the statutory minimum profit percentage.")
            
    with tab5:
        st.markdown("### Practice Exercise")
        st.write("If a Chartered Accountant earns gross professional receipts of ₹40,00,000 and opts for presumptive taxation under Section 44ADA, what is the taxable PGBP income?")
        ans = st.radio("Select:", ["₹20,00,000", "₹40,00,000", "₹16,00,000"])
        if st.button("Check Answer"):
            if "₹20,00,000" in ans:
                st.success("🎉 Correct! 50% of ₹40,00,000 = ₹20,00,000.")
            else:
                st.error("❌ Incorrect. Section 44ADA prescribes a deemed profit rate of 50% for specified professionals.")
                
    with tab6:
        st.markdown("### Revision Checklist")
        st.markdown("- Sec 28: PGBP Chargeability\n- Sec 40(a): Disallowed expenses\n- Sec 44AD: Business Presumptive (6%/8%)\n- Sec 44ADA: Professional Presumptive (50%)")
