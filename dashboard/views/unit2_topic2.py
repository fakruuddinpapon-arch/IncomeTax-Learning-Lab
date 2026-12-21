import streamlit as st

def render():
    st.header("Unit II: Income from Salary and House Property")
    st.subheader("Topic 2: Allowances and Perquisites under Salary")
    
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "📖 Level 1: Complete Understanding", 
        "📝 Level 2: Exam Revision & Notes", 
        "🧮 HRA Exemption Calculator", 
        "❓ Ask Teacher", 
        "✍️ Practice Exercise", 
        "🔍 Revision Checklist"
    ])
    
    with tab1:
        st.markdown("### Level 1: Complete Academic Understanding")
        st.markdown("""
        #### 1. Classification of Allowances [Section 10(13A) & Others]
        Allowances are fixed periodic cash amounts given to employees to meet certain expenses. They are categorized into three types:
        1. **Fully Taxable Allowances:** Dearness Allowance (DA), City Compensatory Allowance (CCA), Tiffin/Lunch Allowance, Servant Allowance.
        2. **Partially Exempt Allowances:** 
           - **House Rent Allowance (HRA) [Sec 10(13A)]:** Least of the following is exempt:
             1. Actual HRA received.
             2. Rent paid minus 10% of Salary.
             3. 50% of salary (for Metro cities - Delhi, Mumbai, Kolkata, Chennai) or 40% (for non-metro cities).
           - **Children Education Allowance:** Exempt up to ₹100 per month per child (max 2 children).
        3. **Fully Exempt Allowances:** Foreign allowance to government employees abroad, sumptuary allowance given to High Court/Supreme Court judges.
        
        #### 2. Meaning of Perquisites [Section 17(2)]
        Perquisites are fringe benefits or amenities provided by the employer over and above cash salary. They can be:
        - **Taxable for all employees:** Rent-free unfurnished/furnished accommodation, gas/electricity/water supply paid by employer, motor car provided for private/official use.
        - **Tax-free perquisites:** Telephone provided at office/home, subsidized lunch in office canteen (up to ₹50 per meal), medical facility in government hospitals.
        """)
        
    with tab2:
        st.markdown("### Level 2: Exam Shortcut & Quick Revision")
        st.markdown("""
        #### Key HRA Formula to Memorize
        $$\text{Exempt HRA} = \min \begin{cases} \text{Actual HRA Received} \\ \text{Rent Paid} - (10\% \times \text{Salary}) \\ 50\% \text{ or } 40\% \text{ of Salary} \end{cases}$$
        
        #### Exam Answers
        - **2-Mark:** Define Perquisites under Section 17(2). (Any casual emolument or benefit attached to an office or position in addition to salary).
        - **5-Mark:** Explain the tax treatment of House Rent Allowance (HRA) under Section 10(13A).
        """)
        
    with tab3:
        st.markdown("### Interactive HRA Exemption Calculator")
        hra_rec = st.number_input("Actual HRA Received per annum (₹):", value=120000, step=10000)
        rent_paid = st.number_input("Actual Rent Paid per annum (₹):", value=150000, step=10000)
        salary = st.number_input("Basic Salary + DA for HRA purpose (₹):", value=400000, step=20000)
        is_metro = st.checkbox("Lives in Metro City (Delhi, Mumbai, Kolkata, Chennai)?", value=True)
        
        if st.button("Calculate HRA Exemption"):
            cond1 = hra_rec
            cond2 = max(0, rent_paid - (0.10 * salary))
            cond3 = (0.50 * salary) if is_metro else (0.40 * salary)
            
            exempt_hra = min(cond1, cond2, cond3)
            taxable_hra = max(0, hra_rec - exempt_hra)
            
            st.success(f"**Exempt HRA (Sec 10(13A)):** ₹{exempt_hra:,.2f}\n\n**Taxable HRA:** ₹{taxable_hra:,.2f}")
            
        st.markdown("---")
        st.code("""
# HRA Exemption Logic in Python
def calculate_hra_exemption(hra_received, rent_paid, salary, is_metro=True):
    c1 = hra_received
    c2 = max(0, rent_paid - (0.10 * salary))
    c3 = (0.50 * salary) if is_metro else (0.40 * salary)
    
    exempt = min(c1, c2, c3)
    taxable = max(0, hra_received - exempt)
    return exempt, taxable
        """, language="python")
        
    with tab4:
        st.markdown("### Ask Your Teacher (Q&A)")
        q = st.text_input("Ask a question about HRA or Perquisites:")
        if q:
            st.write(f"**Teacher's Answer:** Great question about '{q}'. Remember that for HRA calculation, 'Salary' means **Basic Salary + Dearness Allowance (if forming part of retirement benefits) + Commission based on fixed percentage of turnover**.")
            
    with tab5:
        st.markdown("### Practice Exercise")
        st.write("If actual HRA received is ₹1,00,000, rent paid is ₹1,20,000, and 10% of salary is ₹40,000, what is the second condition amount (Rent paid - 10% salary)?")
        ans = st.radio("Select:", ["₹80,000", "₹1,00,000", "₹1,20,000"])
        if st.button("Check Answer"):
            if "₹80,000" in ans:
                st.success("🎉 Correct! ₹1,20,000 - ₹40,000 = ₹80,000.")
            else:
                st.error("❌ Incorrect. Rent paid minus 10% of salary gives ₹80,000.")
                
    with tab6:
        st.markdown("### Revision Checklist")
        st.markdown("- HRA Exemption: Least of 3 rules (Sec 10(13A))\n- Perquisites: Sec 17(2)\n- Fully taxable vs Partially exempt allowances")
