import streamlit as st

def render():
    st.header("Unit I: Basic Concepts of Income Tax")
    st.subheader("Topics 6 & 7: Tax Planning, Avoidance, Evasion, Holiday & Management")
    
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "📖 Level 1: Complete Understanding", 
        "📝 Level 2: Exam Revision & Notes", 
        "🧮 Concept Analyzer", 
        "❓ Ask Teacher", 
        "✍️ Practice Exercise", 
        "🔍 Revision Checklist"
    ])
    
    with tab1:
        st.markdown("### Level 1: Complete Academic Understanding")
        st.markdown("""
        #### 1. Tax Planning vs. Avoidance vs. Evasion (Topic 6)
        - **Tax Planning:** Legal minimization of tax utilizing statutory deductions and exemptions (e.g., Sec 80C). Fully legitimate.
        - **Tax Avoidance:** Utilizing loopholes in tax law to reduce liability without violating literal rules. Ethically gray and countered by GAAR.
        - **Tax Evasion:** Illegal concealment of income or falsification of records. Criminal offense.
        
        #### 2. Tax Holiday & Tax Management (Topic 7)
        - **Tax Holiday:** Temporary tax exemption for new industries in SEZs or backward regions (Sec 10AA).
        - **Tax Management:** Administrative compliance such as timely ITR filing, TDS deduction, and advance tax payments.
        """)
        
    with tab2:
        st.markdown("### Level 2: Exam Shortcut & Quick Revision")
        st.markdown("""
        #### Exam Answers
        - **2-Mark:** Tax Evasion is illegal; Tax Planning is legal.
        - **5-Mark:** Explain Tax Avoidance and loopholes.
        - **10-Mark:** Essay on Planning vs Avoidance vs Evasion with legal consequences.
        """)
        
    with tab3:
        st.markdown("### Interactive Concept Analyzer")
        scenario = st.selectbox("Select Financial Practice:", [
            "Investing ₹1,50,000 in PPF under Section 80C to save tax",
            "Creating complex shell companies to artificially split income and avoid tax",
            "Failing to report cash sales to conceal taxable income"
        ])
        
        if st.button("Analyze Practice"):
            if "PPF" in scenario:
                st.success("🟢 **Tax Planning:** Fully legal, ethical, and encouraged by the Income Tax Act.")
            elif "shell companies" in scenario:
                st.warning("🟡 **Tax Avoidance:** Exploiting legal loopholes. Vulnerable to anti-avoidance regulations (GAAR).")
            else:
                st.error("🔴 **Tax Evasion:** Illegal concealment of income. Attracts severe penalties and prosecution.")
                
    with tab4:
        st.markdown("### Ask Your Teacher (Q&A)")
        q = st.text_input("Ask about Tax Evasion or Planning:")
        if q:
            st.write(f"**Teacher's Answer:** In exam questions, always emphasize that *Tax Planning* works within the intention of the legislature, whereas *Tax Evasion* relies on fraud and deception.")
            
    with tab5:
        st.markdown("### Practice Exercise")
        st.write("Maintaining double sets of account books to hide profits is an example of:")
        ans = st.radio("Select:", ["Tax Planning", "Tax Avoidance", "Tax Evasion"])
        if st.button("Check"):
            if "Tax Evasion" in ans:
                st.success("Correct! Falsifying accounts is illegal tax evasion.")
            else:
                st.error("Incorrect. Falsifying accounts is a criminal offense (tax evasion).")
                
    with tab6:
        st.markdown("### Revision Checklist")
        st.markdown("- Planning = Legal\n- Avoidance = Loopholes\n- Evasion = Illegal Fraud\n- Tax Holiday = SEZ Incentive\n- Tax Management = Compliance")
