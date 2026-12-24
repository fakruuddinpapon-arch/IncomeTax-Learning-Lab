import streamlit as st

def render():
    st.header("Unit IV: Tax Administration and Procedures")
    st.subheader("Topic 3: Infographic Masterclass – Direct Tax Workflow & Compliance")
    
    tab1, tab2, tab3, tab4 = st.tabs([
        "📊 Tax Lifecycle Infographic", 
        "🏛️ Authorities & Hierarchy", 
        "⚖️ Offences & Penalties Summary", 
        "🎯 Exam Revision Infobox"
    ])
    
    with tab1:
        st.markdown("### 🔄 End-to-End Indian Direct Tax Lifecycle")
        st.markdown("This visual workflow illustrates the complete journey of an assessee from earning income to tax assessment and appeals.")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown("""
            <div style="background-color:#EFF6FF; padding:1.2rem; border-radius:0.5rem; border-left:5px solid #3B82F6;">
                <h4>1. Earning & Accounting</h4>
                <p><b>Previous Year (Sec 3):</b> Assessee earns income across 5 Heads (Salary, HP, PGBP, Capital Gains, Other Sources).</p>
            </div>
            """, unsafe_allow_html=True)
        with col2:
            st.markdown("""
            <div style="background-color:#FEF3C7; padding:1.2rem; border-radius:0.5rem; border-left:5px solid #F59E0B;">
                <h4>2. Compliance & Advance Tax</h4>
                <p><b>Pay-As-You-Earn:</b> Assessee pays advance tax in 4 installments (June, Sept, Dec, Mar) if tax liability ≥ ₹10k.</p>
            </div>
            """, unsafe_allow_html=True)
        with col3:
            st.markdown("""
            <div style="background-color:#ECFDF5; padding:1.2rem; border-radius:0.5rem; border-left:5px solid #10B981;">
                <h4>3. Filing & Assessment</h4>
                <p><b>Assessment Year (Sec 2(9)):</b> File ITR (Sec 139). Processed via CPC (Sec 143(1)) or Scrutiny (Sec 143(3)).</p>
            </div>
            """, unsafe_allow_html=True)
            
        st.markdown("---")
        st.info("💡 **Pro Tip for BHU Exams:** Always draw this 3-step lifecycle flowchart in 10-mark questions regarding assessment procedures!")

    with tab2:
        st.markdown("### 🏛️ Hierarchy of Income Tax Authorities")
        st.markdown("""
        The administration and enforcement of direct taxes in India follow a structured hierarchy under the Ministry of Finance:
        
        1. **Central Board of Direct Taxes (CBDT):** Apex statutory body controlling the Income Tax Department.
        2. **Principal Chief Commissioners / Directors General of Income Tax:** Regional supervisory authorities.
        3. **Principal Commissioners / Commissioners of Income Tax (CIT / CIT(A)):** Oversees jurisdictions and hears first-level appeals.
        4. **Joint Commissioners / Assistant Commissioners / Income Tax Officers (AO):** Frontline Assessing Officers responsible for scrutiny and computation.
        """)

    with tab3:
        st.markdown("### ⚖️ Offences, Penalties & Prosecution Summary")
        st.markdown("""
        - **Section 270A:** Penalty for under-reporting of income (50% of tax payable) and misreporting of income (200% of tax payable).
        - **Section 234B & 234C:** Default interest for short-payment or failure to pay advance tax.
        - **Section 276C:** Willful attempt to evade tax, carrying rigorous imprisonment up to 7 years along with financial fines.
        """)

    with tab4:
        st.markdown("### 🎯 Final BHU Examination Quick Infobox")
        st.markdown("""
        - **Most Repeated Question 1:** Difference between Previous Year and Assessment Year.
        - **Most Repeated Question 2:** Partial Integration of Agricultural Income formula.
        - **Most Repeated Question 3:** 180-Day Rule for Depreciation under Section 32.
        - **Most Repeated Question 4:** New Tax Regime [Sec 115BAC] vs. Old Tax Regime deductions.
        - **Most Repeated Question 5:** Advance Tax installment schedule (15%, 45%, 75%, 100%).
        """)
