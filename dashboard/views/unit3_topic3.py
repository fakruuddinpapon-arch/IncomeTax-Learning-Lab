import streamlit as st

def render():
    st.header("Unit III: Capital Gains and Other Sources")
    st.subheader("Topic 3: Income from Other Sources [Sections 56 to 59]")
    
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "📖 Level 1: Complete Understanding", 
        "📝 Level 2: Exam Revision & Notes", 
        "🧮 Other Sources Calculator", 
        "❓ Ask Professor", 
        "✍️ Practice Exercise", 
        "🔍 Revision Checklist"
    ])
    
    with tab1:
        st.markdown("### Level 1: Complete Academic Understanding")
        st.markdown("""
        #### 1. Residual Nature [Section 56]
        "Income from Other Sources" is the fifth and **residual head** of income. Any taxable income that cannot be placed under Salary, House Property, PGBP, or Capital Gains is taxed here.
        
        #### 2. Specific Incomes Included:
        - Dividends from domestic/foreign companies.
        - Interest on bank deposits, securities, or loans.
        - Winnings from lotteries, crosswords, horse races (taxed at flat rates; no expense deductions allowed).
        - **Gifts [Sec 56(2)(x)]:** Cash gifts exceeding ₹50,000 without consideration are fully taxable, unless received from relatives or on marriage.
        """)
        
    with tab2:
        st.markdown("### Level 2: Exam Shortcut & Quick Revision")
        st.markdown("""
        #### Key Rules
        - **Sec 56(1):** Residual head charging provision.
        - **Sec 56(2)(x):** Gifts > ₹50,000 taxable unless from relatives.
        - **Lottery:** Flat 30% tax, zero expense deductions.
        
        #### University Questions
        - **2-Mark:** Why is Other Sources called a residual head?
        - **5-Mark:** Explain the taxability of cash and property gifts under Section 56(2)(x).
        """)
        
    with tab3:
        st.markdown("### Interactive Other Sources Calculator & Python")
        div = st.number_input("Dividend Income (₹):", value=25000, step=5000)
        bank_int = st.number_input("Bank Interest (FD/Savings) (₹):", value=15000, step=5000)
        lottery = st.number_input("Lottery / Game Winnings (₹):", value=0, step=10000)
        gift = st.number_input("Total Cash Gifts Received (₹):", value=60000, step=10000)
        
        if st.button("Compute Income from Other Sources"):
            taxable_gift = gift if gift > 50000 else 0
            total_os = div + bank_int + lottery + taxable_gift
            st.success(f"""
            - **Dividend Income:** ₹{div:,.2f}
            - **Bank Interest:** ₹{bank_int:,.2f}
            - **Lottery Winnings:** ₹{lottery:,.2f}
            - **Taxable Gifts (Exceeding ₹50k):** ₹{taxable_gift:,.2f}
            - **Total Income from Other Sources:** **₹{total_os:,.2f}**
            """)
            
        st.markdown("---")
        st.code("""
taxable_gifts = gifts_received if gifts_received > 50000 else 0
total_other_sources = dividend + bank_interest + lottery + taxable_gifts
        """, language="python")
        
    with tab4:
        st.markdown("### Ask Your Professor (Q&A)")
        q = st.text_input("Ask Professor about Other Sources:")
        if q:
            st.write(f"**Professor's Response:** Splendid question regarding '{q}'. Keep in mind that gifts received from a 'relative' (as defined in the Act, such as parents, siblings, spouse, children) are **100% tax-free**, regardless of how large the amount is!")
            
    with tab5:
        st.markdown("### Practice Exercise")
        st.write("If an individual receives a cash gift of ₹75,000 from a friend on their birthday, is it taxable under Income from Other Sources?")
        ans = st.radio("Select:", ["Yes, fully taxable (₹75,000)", "Only the amount above ₹50,000 is taxable", "No, completely exempt"])
        if st.button("Check Answer"):
            if "Yes, fully taxable" in ans:
                st.success("🎉 Correct! Once aggregate cash gifts exceed ₹50,000 without consideration from non-relatives, the *entire* amount becomes taxable.")
            else:
                st.error("❌ Incorrect. Unlike basic exemption limits, gifts crossing ₹50,000 make the entire sum taxable.")
                
    with tab6:
        st.markdown("### Revision Checklist")
        st.markdown("- Residual Head [Sec 56]\n- Gifts rule [Sec 56(2)(x)] threshold ₹50,000\n- Lottery winnings with zero expense deduction")
