import streamlit as st

def render():
    st.header("Unit III: Capital Gains and Other Sources")
    st.subheader("Topic 7, 8 & 9: New Tax Regime [Sec 115BAC] vs. Old Tax Regime & Tax Liability")
    
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "📖 Level 1: Complete Understanding", 
        "📝 Level 2: Exam Revision & Notes", 
        "🧮 Regime Comparison Calculator", 
        "❓ Ask Professor", 
        "✍️ Practice Exercise", 
        "🔍 Revision Checklist"
    ])
    
    with tab1:
        st.markdown("### Level 1: Complete Academic Understanding")
        st.markdown("""
        #### 1. Old Regime vs. New Tax Regime [Section 115BAC]
        - **Old Tax Regime:** Higher slab starting rates, but permits generous deductions and exemptions (80C, 80D, HRA, Standard Deduction).
        - **New Tax Regime [Sec 115BAC]:** Lower slab rates, but requires forgoing almost all deductions and exemptions.
        
        #### 2. Section 87A Rebate:
        - **Old Regime:** Income up to ₹5,00,000 $\rightarrow$ Max rebate ₹12,500 (Tax becomes zero).
        - **New Regime:** Income up to ₹7,00,000 $\rightarrow$ Max rebate (Tax becomes zero).
        
        #### 3. Cess:
        A flat **4% Health and Education Cess** is added to the final income tax liability.
        """)
        
    with tab2:
        st.markdown("### Level 2: Exam Shortcut & Quick Revision")
        st.markdown("""
        #### Key Differences
        - **Deductions:** Allowed in Old Regime; Not allowed in New Regime.
        - **87A Threshold:** ₹5 Lakhs (Old) vs ₹7 Lakhs (New).
        - **Cess:** 4% mandatory on all tax liabilities.
        
        #### University Questions
        - **2-Mark:** What is the threshold for Section 87A rebate under the New Tax Regime? (₹7,00,000).
        - **5-Mark:** State 3 major deductions foregone under the New Tax Regime.
        """)
        
    with tab3:
        st.markdown("### Interactive Old vs. New Tax Regime Comparison Calculator")
        gti = st.number_input("Gross Total Income (₹):", value=900000, step=50000)
        deductions_old = st.number_input("Eligible Deductions under Old Regime (80C, 80D, etc.) (₹):", value=150000, step=10000)
        
        if st.button("Compare Tax Liabilities"):
            inc_old = max(0, gti - deductions_old)
            inc_new = gti  # No deductions under new regime
            
            # Simple illustrative tax computation
            def calc_t(inc, is_new):
                if is_new:
                    if inc <= 700000: return 0
                    t = (300000 * 0.05) + ((inc - 700000) * 0.10) if inc <= 1000000 else (300000 * 0.05) + (300000 * 0.10) + ((inc - 1000000) * 0.20)
                else:
                    if inc <= 500000: return 0
                    t = (250000 * 0.05) + ((inc - 500000) * 0.20) if inc <= 1000000 else (250000 * 0.05) + (500000 * 0.20) + ((inc - 1000000) * 0.30)
                return t * 1.04 # with 4% cess
                
            tax_old = calc_t(inc_old, False)
            tax_new = calc_t(inc_new, True)
            
            st.success(f"""
            - **Taxable Income (Old Regime):** ₹{inc_old:,.2f} | **Tax Liability:** **₹{tax_old:,.2f}**
            - **Taxable Income (New Regime):** ₹{inc_new:,.2f} | **Tax Liability:** **₹{tax_new:,.2f}**
            """)
            
        st.markdown("---")
        st.code("""
inc_old = max(0, gti - deductions_old)
inc_new = gti
tax_old = compute_tax(inc_old, old_slabs) * 1.04
tax_new = compute_tax(inc_new, new_slabs) * 1.04
        """, language="python")
        
    with tab4:
        st.markdown("### Ask Your Professor (Q&A)")
        q = st.text_input("Ask Professor about Tax Regimes:")
        if q:
            st.write(f"**Professor's Response:** An excellent question regarding '{q}'. As a rule of thumb, if a taxpayer has heavy deductions under Section 80C, 80D, and Home Loan interest, the Old Regime is usually better. If they have minimal deductions, the New Tax Regime saves more tax due to lower slab rates!")
            
    with tab5:
        st.markdown("### Practice Exercise")
        st.write("What is the Health and Education Cess percentage added to income tax liability?")
        ans = st.radio("Select:", ["2%", "4%", "10%"])
        if st.button("Check Answer"):
            if "4%" in ans:
                st.success("🎉 Correct! A flat 4% Health and Education Cess is levied on all tax liabilities.")
            else:
                st.error("❌ Incorrect. The statutory cess is 4%.")
                
    with tab6:
        st.markdown("### Revision Checklist")
        st.markdown("- Sec 115BAC: New Tax Regime\n- Rebate Sec 87A (₹7L for New, ₹5L for Old)\n- 4% Cess mandatory")
