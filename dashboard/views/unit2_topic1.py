import streamlit as st

def render():
    st.header("Unit II: Income from Salary and House Property")
    st.subheader("Topic 1: Basic Concepts of Salary & Computations")
    
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "📖 Level 1: Complete Understanding", 
        "📝 Level 2: Exam Revision & Notes", 
        "🧮 Salary Calculator", 
        "❓ Ask Teacher", 
        "✍️ Practice Exercise", 
        "🔍 Revision Checklist"
    ])
    
    with tab1:
        st.markdown("### Level 1: Complete Academic Understanding")
        st.markdown("""
        #### 1. Chargeability [Section 15]
        Salary is taxable under Section 15 provided there is a strict **Employer-Employee relationship** (master-servant). 
        
        #### 2. Components of Salary
        - **Basic Salary:** Fixed regular pay.
        - **Allowances:** HRA, DA, transport allowance.
        - **Perquisites [Sec 17(2)]:** Rent-free accommodation, free car, etc.
        
        #### 3. Deductions [Section 16]
        1. **Standard Deduction:** ₹50,000 / ₹75,000.
        2. **Entertainment Allowance:** For government employees only.
        3. **Professional Tax:** Actual tax paid.
        """)
        
    with tab2:
        st.markdown("### Level 2: Exam Shortcut & Quick Revision")
        st.markdown("""
        #### Exam Answers
        - **2-Mark:** Partner's salary is not taxable under salary (no employer-employee relationship).
        - **5-Mark:** Explain Standard Deduction under Section 16(i).
        - **10-Mark:** Full computation of salary income with allowances and perquisites.
        """)
        
    with tab3:
        st.markdown("### Interactive Salary Calculator & Python")
        basic = st.number_input("Basic Salary (₹):", value=600000, step=50000)
        da = st.number_input("Dearness Allowance (DA) (₹):", value=100000, step=10000)
        hra_rec = st.number_input("HRA Received (₹):", value=120000, step=10000)
        hra_ex = st.number_input("HRA Exempt under Sec 10(13A) (₹):", value=80000, step=10000)
        std_ded = st.number_input("Standard Deduction (₹):", value=50000, step=5000)
        prof_tax = st.number_input("Professional Tax Paid (₹):", value=2500, step=500)
        
        if st.button("Compute Salary Income"):
            taxable_hra = max(0, hra_rec - hra_ex)
            gross = basic + da + taxable_hra
            ded = std_ded + prof_tax
            net = max(0, gross - ded)
            st.success(f"**Gross Salary:** ₹{gross:,}\n\n**Total Deductions (Sec 16):** ₹{ded:,}\n\n**Net Income from Salary:** ₹{net:,}")
            
        st.markdown("---")
        st.code("""
def compute_salary_income(basic, da, hra_received, hra_exempt, standard_deduction=50000, professional_tax=2500):
    taxable_hra = max(0, hra_received - hra_exempt)
    gross_salary = basic + da + taxable_hra
    total_deductions = standard_deduction + professional_tax
    net_salary = max(0, gross_salary - total_deductions)
    return gross_salary, total_deductions, net_salary
        """, language="python")
        
    with tab4:
        st.markdown("### Ask Your Teacher (Q&A)")
        q = st.text_input("Ask about Salary Income:")
        if q:
            st.write(f"**Teacher's Answer:** Always remember that the golden rule of Salary Income is the existence of an employer-employee relationship. If that relationship is absent, it falls under another head!")
            
    with tab5:
        st.markdown("### Practice Exercise")
        st.write("If Gross Salary is ₹8,00,000 and Standard Deduction is ₹50,000 with Professional Tax of ₹2,500, what is the Net Salary?")
        ans = st.radio("Select:", ["₹7,47,500", "₹8,00,000", "₹7,50,000"])
        if st.button("Check"):
            if "₹7,47,500" in ans:
                st.success("🎉 Correct! $8,00,000 - (50,000 + 2,500) = ₹7,47,500$.")
            else:
                st.error("❌ Incorrect. Subtract all Section 16 deductions from Gross Salary.")
                
    with tab6:
        st.markdown("### Revision Checklist")
        st.markdown("- Sec 15: Chargeability\n- Employer-Employee relationship\n- Sec 16: Standard Deduction & Professional Tax")
