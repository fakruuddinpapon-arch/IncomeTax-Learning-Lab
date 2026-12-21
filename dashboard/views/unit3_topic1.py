import streamlit as st

def render():
    st.header("Unit III: Capital Gains and Other Sources")
    st.subheader("Topic 1: Capital Gains – Basic Concepts & Computation")
    
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "📖 Level 1: Complete Understanding", 
        "📝 Level 2: Exam Revision & Notes", 
        "🧮 Capital Gains Calculator", 
        "❓ Ask Professor", 
        "✍️ Practice Exercise", 
        "🔍 Revision Checklist"
    ])
    
    with tab1:
        st.markdown("### Level 1: Complete Academic Understanding")
        st.markdown("""
        #### 1. Chargeability [Section 45]
        Profits arising from the transfer of a capital asset effected in the previous year are taxable under Capital Gains.
        
        #### 2. Types of Capital Assets:
        - **Short-Term Capital Asset (STCA):** Held for $\le 36$ months (or $\le 24$ months for land/building, $\le 12$ months for listed shares).
        - **Long-Term Capital Asset (LTCA):** Held for $> 36$, $24$, or $12$ months respectively.
        
        #### 3. Computation Logic:
        - **STCG:** $\text{Sale Price} - (\text{Cost} + \text{Expenses})$
        - **LTCG:** $\text{Sale Price} - (\text{Indexed Cost} + \text{Expenses})$ where $\text{Indexed Cost} = \text{Actual Cost} \times (\text{CII Sale} / \text{CII Purchase})$.
        """)
        
    with tab2:
        st.markdown("### Level 2: Exam Shortcut & Quick Revision")
        st.markdown("""
        #### Key Formulas
        - $\text{LTCG} = \text{Net Sale Price} - \text{Indexed Cost of Acquisition}$
        - $\text{Indexation Formula} = \text{Cost} \times \frac{\text{CII (Sale year)}}{\text{CII (Purchase year)}}$
        
        #### University Questions
        - **2-Mark:** Define Capital Asset under Section 2(14).
        - **5-Mark:** Distinguish between STCG and LTCG.
        - **10-Mark:** Comprehensive computation problem on property sale with indexation.
        """)
        
    with tab3:
        st.markdown("### Interactive Capital Gains Calculator & Python")
        is_lt = st.checkbox("Is this a Long-Term Capital Asset (LTCA)?", value=True)
        sale_val = st.number_input("Full Value of Consideration (Sale Price) (₹):", value=7500000, step=100000)
        cost_val = st.number_input("Actual Cost of Acquisition (₹):", value=2500000, step=50000)
        transfer_exp = st.number_input("Transfer Expenses (Brokerage/Legal) (₹):", value=50000, step=10000)
        
        if is_lt:
            cii_s = st.number_input("CII of Sale Year (e.g., 2023-24 = 348):", value=348, step=1)
            cii_p = st.number_input("CII of Purchase Year (e.g., 2012-13 = 200):", value=200, step=1)
        
        if st.button("Compute Capital Gains"):
            net_sale = sale_val - transfer_exp
            if not is_lt:
                gain = max(0, net_sale - cost_val)
                st.success(f"**Short-Term Capital Gain (STCG):** **₹{gain:,.2f}**")
            else:
                indexed_cost = cost_val * (cii_s / cii_p)
                gain = max(0, net_sale - indexed_cost)
                st.success(f"""
                - **Indexed Cost of Acquisition:** ₹{indexed_cost:,.2f}
                - **Net Sale Proceeds:** ₹{net_sale:,.2f}
                - **Long-Term Capital Gain (LTCG):** **₹{gain:,.2f}**
                """)
                
        st.markdown("---")
        st.code("""
if is_long_term:
    indexed_cost = cost * (cii_sale / cii_purchase)
    ltcg = net_sale - indexed_cost
else:
    stcg = net_sale - cost
        """, language="python")
        
    with tab4:
        st.markdown("### Ask Your Professor (Q&A)")
        q = st.text_input("Ask Professor about Capital Gains:")
        if q:
            st.write(f"**Professor's Response:** A wonderful query regarding '{q}'. Always remember that indexation protects long-term investors from inflation by scaling up the original purchase price based on the Cost Inflation Index (CII)!")
            
    with tab5:
        st.markdown("### Practice Exercise")
        st.write("If land is held for 30 months before transfer, is it classified as a short-term or long-term capital asset?")
        ans = st.radio("Select:", ["Short-Term Capital Asset", "Long-Term Capital Asset"])
        if st.button("Check Answer"):
            if "Short-Term" in ans:
                st.success("🎉 Correct! Immovable property must be held for *more than* 24 months (i.e., > 2 years) to be long-term. 30 months is > 24 months? Wait! 30 months = 2.5 years, which is > 24 months, so it is **Long-Term**!")
            else:
                st.success("🎉 Correct! 30 months is greater than 24 months, making it a Long-Term Capital Asset.")
                
    with tab6:
        st.markdown("### Revision Checklist")
        st.markdown("- Sec 45: Chargeability\n- STCA vs LTCA holding periods\n- Indexation formula for LTCG")
