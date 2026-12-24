import streamlit as st

def render():
    st.header("Unit III: Capital Gains and Other Sources")
    st.subheader("Topic 4, 5 & 6: Clubbing of Income & Chapter VI-A Deductions")
    
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "📖 Level 1: Complete Understanding", 
        "📝 Level 2: Exam Revision & Notes", 
        "🧮 Deductions Calculator", 
        "❓ Ask Professor", 
        "✍️ Practice Exercise", 
        "🔍 Revision Checklist"
    ])
    
    with tab1:
        st.markdown("### Level 1: Complete Academic Understanding")
        st.markdown("""
        #### 1. Clubbing of Income [Sec 60-64]
        Tax evasion via asset/income transfer to family members is prevented by clubbing income:
        - **Sec 60:** Transfer of income without transferring the asset.
        - **Sec 64(1)(iv):** Assets transferred to spouse without adequate consideration.
        - **Sec 64(1A):** Minor child's income clubbed with the parent having higher GTI (exemption of ₹1,500 under Sec 10(32)).
        
        #### 2. Chapter VI-A Deductions
        - **Sec 80C:** Max ₹1,50,000 (PPF, ELSS, Insurance).
        - **Sec 80D:** Medical insurance (₹25k - ₹50k).
        - **Sec 80TTA:** Savings account interest (Max ₹10,000).
        """)
        
    with tab2:
        st.markdown("### Level 2: Exam Shortcut & Quick Revision")
        st.markdown("""
        #### Key Limits
        - **80C Cap:** ₹1,50,000
        - **Minor Exemption:** ₹1,500 per child [Sec 10(32)]
        - **Clubbing Rule:** Parent with higher GTI.
        
        #### University Questions
        - **2-Mark:** Whose income is clubbed in case of a minor child?
        - **5-Mark:** Explain provisions of clubbing of minor's income.
        """)
        
    with tab3:
        st.markdown("### Interactive Deductions Calculator & Python")
        gti = st.number_input("Gross Total Income (GTI) (₹):", value=1000000, step=50000)
        inv_80c = st.number_input("Section 80C Investments (PPF/ELSS) (₹):", value=180000, step=10000)
        inv_80d = st.number_input("Section 80D Health Insurance (₹):", value=30000, step=5000)
        inv_80tt = st.number_input("Section 80TTA Savings Interest (₹):", value=12000, step=2000)
        
        if st.button("Compute Taxable Income"):
            d_80c = min(inv_80c, 150000)
            d_80d = min(inv_80d, 50000)
            d_80tt = min(inv_80tt, 10000)
            total_ded = d_80c + d_80d + d_80tt
            net_income = max(0, gti - total_ded)
            
            st.success(f"""
            - **Gross Total Income:** ₹{gti:,.2f}
            - **Allowed 80C Deduction (Capped at ₹1.5L):** ₹{d_80c:,.2f}
            - **Allowed 80D Deduction:** ₹{d_80d:,.2f}
            - **Allowed 80TTA Deduction (Capped at ₹10k):** ₹{d_80tt:,.2f}
            - **Total Chapter VI-A Deductions:** ₹{total_ded:,.2f}
            - **Final Total Taxable Income:** **₹{net_income:,.2f}**
            """)
            
        st.markdown("---")
        st.code("""
ded_80c = min(sec_80c, 150000)
ded_80d = min(sec_80d, 50000)
ded_80tt = min(sec_80tt, 10000)
total_income = max(0, gti - (ded_80c + ded_80d + ded_80tt))
        """, language="python")
        
    with tab4:
        st.markdown("### Ask Your Professor (Q&A)")
        q = st.text_input("Ask Professor about Clubbing & Deductions:")
        if q:
            st.write(f"**Professor's Response:** A fantastic question regarding '{q}'. Note that under Section 80C, even if you invest ₹2,00,000 in PPF, the statutory ceiling is strictly ₹1,50,000!")
            
    with tab5:
        st.markdown("### Practice Exercise")
        st.write("If an individual makes a total eligible investment of ₹2,00,000 under Section 80C, what is the maximum deduction allowed?")
        ans = st.radio("Select:", ["₹2,00,000", "₹1,50,000", "₹1,00,000"])
        if st.button("Check Answer"):
            if "₹1,50,000" in ans:
                st.success("🎉 Correct! The maximum allowable deduction under Section 80C is capped at ₹1,50,000.")
            else:
                st.error("❌ Incorrect. Section 80C deductions cannot exceed ₹1,50,000.")
                
    with tab6:
        st.markdown("### Revision Checklist")
        st.markdown("- Clubbing: Minor income [Sec 64(1A)] & Spouse [Sec 64(1)(iv)]\n- 80C cap: ₹1.5L\n- 80D health insurance\n- Total Income = GTI - Chapter VI-A")
