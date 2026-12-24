import streamlit as st

def render():
    st.header("Unit IV: Tax Administration and Procedures")
    st.subheader("Topic 2, 3, 4 & 5: Advance Tax & Assessment Procedures")
    
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "📖 Level 1: Complete Understanding", 
        "📝 Level 2: Exam Revision & Notes", 
        "🧮 Advance Tax Scheduler", 
        "❓ Ask Professor", 
        "✍️ Practice Exercise", 
        "🔍 Revision Checklist"
    ])
    
    with tab1:
        st.markdown("### Level 1: Complete Academic Understanding")
        st.markdown("""
        #### 1. Advance Tax [Sec 208-219]
        - **Pay-as-you-earn principle:** Tax is paid in installments during the financial year.
        - **Threshold:** Payable if estimated tax liability is **₹10,000 or more**.
        - **Installments:** 15% (June 15) $\rightarrow$ 45% (Sept 15) $\rightarrow$ 75% (Dec 15) $\rightarrow$ 100% (March 15).
        
        #### 2. Assessment Procedures [Sec 139-153]
        - **Self-Assessment [Sec 140A]:** Tax paid before filing ITR.
        - **Summary Assessment [Sec 143(1)]:** Automated CPC electronic processing.
        - **Scrutiny Assessment [Sec 143(3)]:** Detailed AO examination.
        - **Best Judgment [Sec 144]:** Assessment by AO on default or non-cooperation.
        """)
        
    with tab2:
        st.markdown("### Level 2: Exam Shortcut & Quick Revision")
        st.markdown("""
        #### Key Deadlines & Thresholds
        - ₹10,000 tax liability trigger.
        - Installments: 15%, 45%, 75%, 100%.
        - Default Interest: Sections 234B & 234C.
        
        #### University Questions
        - **2-Mark:** When is advance tax payable? (When tax liability $\ge$ ₹10,000).
        - **5-Mark:** Explain the installment schedule for advance tax.
        """)
        
    with tab3:
        st.markdown("### Interactive Advance Tax Scheduler & Python")
        tax_est = st.number_input("Estimated Annual Tax Liability (₹):", value=150000, step=10000)
        
        if st.button("Generate Advance Tax Schedule"):
            if tax_est < 10000:
                st.warning("Advance tax is not mandatory as estimated liability is below ₹10,000.")
            else:
                q1 = tax_est * 0.15
                q2 = tax_est * 0.45
                q3 = tax_est * 0.75
                q4 = tax_est * 1.00
                st.success(f"""
                - **By June 15 (15%):** ₹{q1:,.2f}
                - **By September 15 (45% cumulative):** ₹{q2:,.2f}
                - **By December 15 (75% cumulative):** ₹{q3:,.2f}
                - **By March 15 (100% cumulative):** ₹{q4:,.2f}
                """)
                
        st.markdown("---")
        st.code("""
if tax_liability >= 10000:
    june_15 = tax_liability * 0.15
    sept_15 = tax_liability * 0.45
    dec_15 = tax_liability * 0.75
    march_15 = tax_liability * 1.00
        """, language="python")
        
    with tab4:
        st.markdown("### Ask Your Professor (Q&A)")
        q = st.text_input("Ask Professor about Advance Tax & Assessment:")
        if q:
            st.write(f"**Professor's Response:** A brilliant question about '{q}'. Remember that Summary Assessment under Section 143(1) is done electronically by computers at the CPC without any physical human intervention!")
            
    with tab5:
        st.markdown("### Practice Exercise")
        st.write("What is the cumulative percentage of advance tax due by December 15 for non-company taxpayers?")
        ans = st.radio("Select:", ["15%", "45%", "75%", "100%"])
        if st.button("Check Answer"):
            if "75%" in ans:
                st.success("🎉 Correct! The third installment due by December 15 requires 75% cumulative payment.")
            else:
                st.error("❌ Incorrect. The December installment requires 75% cumulative payment.")
                
    with tab6:
        st.markdown("### Revision Checklist")
        st.markdown("- Sec 208: Advance tax threshold (₹10k)\n- 4 Installments (15%, 45%, 75%, 100%)\n- Sec 143(1) Summary vs Sec 143(3) Scrutiny assessment")
