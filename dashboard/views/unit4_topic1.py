import streamlit as st

def render():
    st.header("Unit IV: Tax Administration and Procedures")
    st.subheader("Topic 1: Assessment of Hindu Undivided Families (HUF)")
    
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "📖 Level 1: Complete Understanding", 
        "📝 Level 2: Exam Revision & Notes", 
        "🧮 HUF Tax Calculator", 
        "❓ Ask Professor", 
        "✍️ Practice Exercise", 
        "🔍 Revision Checklist"
    ])
    
    with tab1:
        st.markdown("### Level 1: Complete Academic Understanding")
        st.markdown("""
        #### 1. HUF as a Tax Entity [Section 2(31)]
        A Hindu Undivided Family is recognized as a separate, independent "Person" and taxable entity under income tax law.
        
        #### 2. Schools of Hindu Law:
        - **Mitakshara:** Coparceners acquire rights in ancestral property by birth (prevalent across India).
        - **Dayabhaga:** Rights accrue only upon the death of the father (West Bengal & Assam).
        
        #### 3. Computation Rules:
        - Income includes business profits, property rent, and capital gains.
        - **Karta's Salary:** Allowed as a business deduction if paid under a genuine commercial agreement.
        - HUF enjoys identical basic exemption limits to individuals, but cannot claim deductions like NPS under Sec 80CCD(1B).
        """)
        
    with tab2:
        st.markdown("### Level 2: Exam Shortcut & Quick Revision")
        st.markdown("""
        #### Key Concepts
        - HUF $\rightarrow$ Distinct entity under Sec 2(31).
        - Single individual cannot form an HUF.
        - Karta manages the family estate.
        
        #### University Questions
        - **2-Mark:** Can a single individual create an HUF? (No, requires common ancestor and multiple coparceners).
        - **5-Mark:** Explain Mitakshara vs Dayabhaga schools of law.
        """)
        
    with tab3:
        st.markdown("### Interactive HUF Tax Calculator & Python")
        biz_inc = st.number_input("HUF Business Income (PGBP) (₹):", value=800000, step=50000)
        prop_inc = st.number_input("HUF House Property Income (₹):", value=200000, step=20000)
        karta_sal = st.number_input("Genuine Karta Salary Deduction (₹):", value=150000, step=25000)
        
        if st.button("Compute HUF Tax Liability"):
            net_ti = max(0, (biz_inc + prop_inc) - karta_sal)
            # Illustrative tax computation
            tax = (250000 * 0.05) + ((net_ti - 500000) * 0.20) if net_ti > 500000 else (net_ti - 250000) * 0.05 if net_ti > 250000 else 0
            if net_ti > 1000000:
                tax = (250000 * 0.05) + (500000 * 0.20) + ((net_ti - 1000000) * 0.30)
            final_tax = tax * 1.04
            
            st.success(f"""
            - **Gross HUF Income:** ₹{(biz_inc + prop_inc):,.2f}
            - **Net Taxable Income of HUF:** ₹{net_ti:,.2f}
            - **Total Tax Liability (Including 4% Cess):** **₹{final_tax:,.2f}**
            """)
            
        st.markdown("---")
        st.code("""
gross_huf_income = huf_business_income + huf_property_income
net_taxable_income = max(0, gross_huf_income - karth_salary_deduction)
final_tax = compute_tax_slabs(net_taxable_income) * 1.04
        """, language="python")
        
    with tab4:
        st.markdown("### Ask Your Professor (Q&A)")
        q = st.text_input("Ask Professor about HUF Assessment:")
        if q:
            st.write(f"**Professor's Response:** An excellent question regarding '{q}'. Remember that an HUF gets its own separate PAN card and basic exemption limit, making it a very effective tax-planning instrument for joint families in India!")
            
    with tab5:
        st.markdown("### Practice Exercise")
        st.write("Is a single unmarried male individual capable of forming an HUF under the Income Tax Act?")
        ans = st.radio("Select:", ["Yes", "No"])
        if st.button("Check Answer"):
            if "No" in ans:
                st.success("🎉 Correct! An HUF requires multiple family members / coparceners.")
            else:
                st.error("❌ Incorrect. A single individual cannot constitute an HUF.")
                
    with tab6:
        st.markdown("### Revision Checklist")
        st.markdown("- Sec 2(31): HUF as Person\n- Mitakshara vs Dayabhaga\n- Separate PAN & basic exemption limit")
