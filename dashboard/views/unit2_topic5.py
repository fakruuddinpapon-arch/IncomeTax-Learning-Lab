import streamlit as st

def render():
    st.header("Unit II: Income from Salary and House Property")
    st.subheader("Topic 5: Depreciation Allowance [Section 32]")
    
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "📖 Level 1: Complete Understanding", 
        "📝 Level 2: Exam Revision & Notes", 
        "🧮 Depreciation Calculator", 
        "❓ Ask Professor", 
        "✍️ Practice Exercise", 
        "🔍 Revision Checklist"
    ])
    
    with tab1:
        st.markdown("### Level 1: Complete Academic Understanding")
        st.markdown("""
        #### 1. Concept of Depreciation [Section 32]
        Depreciation is allowed as a statutory deduction from PGBP income due to wear and tear of assets.
        - **Block of Assets Concept:** Depreciation is calculated collectively on a group of assets falling within a class carrying the same depreciation rate.
        
        #### 2. Mandatory Conditions:
        1. Assessee must own the asset.
        2. Asset must be used for business/profession during the previous year.
        3. Calculated on WDV of the Block.
        
        #### 3. The 180-Day Rule:
        If an asset is acquired and put to use for **less than 180 days** in the year of acquisition, depreciation is restricted to **50%** of the normal rate.
        """)
        
    with tab2:
        st.markdown("### Level 2: Exam Shortcut & Quick Revision")
        st.markdown("""
        #### Key Formulas
        - $\text{Depreciation} = \text{WDV Base} \times \text{Rate}$
        - Assets used $< 180$ days get $50\%$ rate.
        
        #### University Questions
        - **2-Mark:** Define Block of Assets.
        - **5-Mark:** Explain the 180-day rule under Section 32.
        - **10-Mark:** Comprehensive WDV and depreciation computation problem.
        """)
        
    with tab3:
        st.markdown("### Interactive Depreciation Calculator & Python")
        op_wdv = st.number_input("Opening WDV of Block (₹):", value=1000000, step=50000)
        acq_full = st.number_input("Additions (Used >= 180 days) (₹):", value=300000, step=50000)
        acq_half = st.number_input("Additions (Used < 180 days) (₹):", value=200000, step=50000)
        sales = st.number_input("Sale Proceeds of Assets Sold (₹):", value=50000, step=10000)
        rate = st.number_input("Prescribed Depreciation Rate (%):", value=15.0, step=5.0)
        
        if st.button("Compute Depreciation & Closing WDV"):
            base_wdv = max(0, op_wdv + acq_full + acq_half - sales)
            dep_short = acq_half * (rate / 100.0) * 0.50
            rem_base = max(0, base_wdv - acq_half)
            dep_rem = rem_base * (rate / 100.0)
            total_dep = dep_rem + dep_short
            cls_wdv = base_wdv - total_dep
            
            st.success(f"""
            - **Base WDV for Depreciation:** ₹{base_wdv:,.2f}
            - **Depreciation on Short-Term Asset (<180 days):** ₹{dep_short:,.2f}
            - **Depreciation on Remaining Block:** ₹{dep_rem:,.2f}
            - **Total Depreciation Allowed [Sec 32]:** **₹{total_dep:,.2f}**
            - **Closing WDV of Block:** **₹{cls_wdv:,.2f}**
            """)
            
        st.markdown("---")
        st.code("""
base_wdv = opening_wdv + acq_full + acq_half - sales_proceeds
dep_short = acq_half * (rate / 100) * 0.50
dep_rem = max(0, base_wdv - acq_half) * (rate / 100)
total_dep = dep_rem + dep_short
        """, language="python")
        
    with tab4:
        st.markdown("### Ask Your Professor (Q&A)")
        q = st.text_input("Ask Professor about Depreciation:")
        if q:
            st.write(f"**Professor's Response:** A stellar question about '{q}'. Remember that unlike company accounting where depreciation is optional or depends on straight lines, income tax depreciation under Section 32 is *mandatory* and computed strictly on the diminishing balance (WDV) block method!")
            
    with tab5:
        st.markdown("### Practice Exercise")
        st.write("If a machinery with a normal depreciation rate of 20% is purchased and put to use for 90 days in the year, what is the effective depreciation rate applied?")
        ans = st.radio("Select:", ["20%", "10%", "5%"])
        if st.button("Check Answer"):
            if "10%" in ans:
                st.success("🎉 Correct! Since use is less than 180 days, the 180-day rule applies, giving 50% of 20% = 10%.")
            else:
                st.error("❌ Incorrect. Assets used for less than 180 days get half the normal rate.")
                
    with tab6:
        st.markdown("### Revision Checklist")
        st.markdown("- Sec 32: Depreciation Allowance\n- Block of Assets concept\n- 180-Day Rule (50% depreciation)")
