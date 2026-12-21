import streamlit as st

def render():
    st.header("Unit III: Capital Gains and Other Sources")
    st.subheader("Topic 2: Capital Gains Exemptions [Sections 54, 54B, 54EC, 54F]")
    
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "📖 Level 1: Complete Understanding", 
        "📝 Level 2: Exam Revision & Notes", 
        "🧮 Exemption Calculator", 
        "❓ Ask Professor", 
        "✍️ Practice Exercise", 
        "🔍 Revision Checklist"
    ])
    
    with tab1:
        st.markdown("### Level 1: Complete Academic Understanding")
        st.markdown("""
        #### 1. Overview of Capital Gain Exemptions
        To encourage investment in housing and infrastructure, the Income Tax Act provides tax relief under Sections 54, 54B, 54EC, and 54F when Long-Term Capital Gains (LTCG) are reinvested.
        
        #### 2. Key Sections:
        - **Section 54:** LTCG on residential house reinvested in *another residential house in India* (Purchase within 2 yrs / Construct within 3 yrs).
        - **Section 54B:** LTCG on urban agricultural land reinvested in *agricultural land* within 2 years.
        - **Section 54EC:** LTCG on land/building reinvested in *NHAI/REC bonds* within 6 months (Max ₹50 lakhs).
        - **Section 54F:** LTCG on any asset (other than house) where *entire net sale consideration* is reinvested in a residential house.
        """)
        
    with tab2:
        st.markdown("### Level 2: Exam Shortcut & Quick Revision")
        st.markdown("""
        #### Quick Summary
        - **Sec 54:** House $\rightarrow$ House (LTCG invested)
        - **Sec 54EC:** Land/Building $\rightarrow$ NHAI/REC Bonds (Max ₹50L, within 6 months)
        - **Sec 54F:** Any Asset $\rightarrow$ House (Entire Sale Consideration invested)
        
        #### University Questions
        - **2-Mark:** What is the bond investment limit under Section 54EC? (₹50 Lakhs).
        - **5-Mark:** State the time limits for purchasing a new house under Section 54.
        """)
        
    with tab3:
        st.markdown("### Interactive Exemption Calculator & Python")
        sec = st.selectbox("Select Exemption Section:", ["Section 54 (Residential House)", "Section 54EC (Specified Bonds)", "Section 54F (Other Asset to House)"])
        ltcg = st.number_input("Long-Term Capital Gain (LTCG) (₹):", value=4000000, step=100000)
        invested = st.number_input("Amount Reinvested (₹):", value=3500000, step=100000)
        
        if st.button("Compute Taxable LTCG"):
            if "54EC" in sec:
                effective_inv = min(invested, 5000000)
                ex = min(ltcg, effective_inv)
            else:
                ex = min(ltcg, invested)
            taxable = max(0, ltcg - ex)
            
            st.success(f"""
            - **Long-Term Capital Gain:** ₹{ltcg:,.2f}
            - **Exemption Claimed:** ₹{ex:,.2f}
            - **Taxable Long-Term Capital Gain:** **₹{taxable:,.2f}**
            """)
            
        st.markdown("---")
        st.code("""
# Exemption Computation Logic
if section == "54EC":
    effective_investment = min(amount_invested, 5000000)
    exemption = min(ltcg, effective_investment)
else:
    exemption = min(ltcg, amount_invested)
taxable_ltcg = max(0, ltcg - exemption)
        """, language="python")
        
    with tab4:
        st.markdown("### Ask Your Professor (Q&A)")
        q = st.text_input("Ask Professor about Capital Gains Exemptions:")
        if q:
            st.write(f"**Professor's Response:** Splendid question regarding '{q}'. Notice that under Section 54F, the assessee must reinvest the *entire net sale consideration* (not just the capital gain) to claim 100% exemption, whereas under Section 54, reinvesting the capital gain alone suffices!")
            
    with tab5:
        st.markdown("### Practice Exercise")
        st.write("What is the time limit within which capital gains must be invested in NHAI or REC bonds under Section 54EC?")
        ans = st.radio("Select:", ["6 Months", "2 Years", "3 Years"])
        if st.button("Check Answer"):
            if "6 Months" in ans:
                st.success("🎉 Correct! Investment in Section 54EC bonds must be made within 6 months from the date of transfer.")
            else:
                st.error("❌ Incorrect. Section 54EC requires bond investment within 6 months.")
                
    with tab6:
        st.markdown("### Revision Checklist")
        st.markdown("- Sec 54: House to House\n- Sec 54EC: NHAI/REC bonds (Max ₹50L, 6 months)\n- Sec 54F: Full sale consideration reinvested")
