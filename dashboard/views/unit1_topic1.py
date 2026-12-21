import streamlit as st

def render():
    st.header("Unit I: Basic Concepts of Income Tax")
    st.subheader("Topic 1: Previous Year and Assessment Year")
    
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "📖 Simple Explanation", 
        "📝 Exam-Ready Answer", 
        "🧮 Numerical & Python", 
        "❓ Ask Teacher", 
        "✍️ Practice Exercise", 
        "🔍 Revision Notes"
    ])
    
    with tab1:
        st.markdown("### 1. Simple English Explanation")
        st.write("""
        Under the Indian Income Tax Act, 1961, tax is calculated on the income earned during a specific financial year, but it is paid and assessed in the subsequent financial year.
        
        - **Previous Year (Section 3):** The financial year (1st April to 31st March) in which you **earn** the income.
        - **Assessment Year (Section 2(9)):** The financial year immediately following the previous year in which that income is **examined, calculated, and taxed**.
        """)
        
        st.markdown("### 2. Bengali Explanation (বাংলায় সহজ ব্যাখ্যা)")
        st.markdown("""
        > যে আর্থিক বছরে (১লা এপ্রিল থেকে ৩১শে মার্চ) আপনি আয় উপার্জন করেন তাকে **Previous Year (পূর্ববর্তী বছর)** বলে, আর যে বছরে সেই আয়ের ওপর হিসাব করে ট্যাক্স দিতে হয় বা মূল্যায়ন করা হয় তাকে **Assessment Year (মূল্যায়ন বছর)** বলে। যেমন: ২০২৫-২৬ সালের আয় ২০২৫-২৬ আর্থিক বছরে অর্জিত হয়ে ২০২৬-২৭ আর্থিক বছরে করের আওতায় আসবে।
        """)
        
    with tab2:
        st.markdown("### Exam-Ready Answer (BHU B.Com Examination)")
        st.markdown("""
        **Q: Define Previous Year and Assessment Year under the Income Tax Act, 1961. State exceptions.**
        
        1. **Introduction:** Under the Income Tax Act, 1961, income earned in a financial year is assessed in the subsequent financial year.
        2. **Assessment Year [Section 2(9)]:** 
           - Means a period of 12 months commencing on 1st April every year and ending on 31st March of the next year.
           - It is the year in which income earned in the previous year is evaluated and tax is computed.
        3. **Previous Year [Section 3]:**
           - Means the financial year immediately preceding the assessment year. It is the year in which income is earned.
           - Example: For Assessment Year 2026–27, the Previous Year is 2025–26.
        4. **Exceptions to General Rule:**
           - Income of non-residents leaving India (Section 174).
           - Discontinued business (Section 176).
           - Persons transferring assets to avoid tax (Section 175).
        """)
        
    with tab3:
        st.markdown("### Numerical Example & Python Implementation")
        st.write("**Scenario:** Mr. Rajesh earns ₹6,00,000 between 1st April 2025 and 31st March 2026.")
        
        col1, col2 = st.columns(2)
        with col1:
            st.info("**Calculation Steps:**\n1. Earning Period: 2025-26 $\rightarrow$ Previous Year\n2. Tax Assessment: 2026-27 $\rightarrow$ Assessment Year")
        with col2:
            py_start = st.number_input("Enter Previous Year Start Year:", value=2025, step=1)
            py_end = py_start + 1
            ay_start = py_end
            ay_end = ay_start + 1
            st.success(f"**Previous Year:** {py_start}-{str(py_end)[-2:]}\n\n**Assessment Year:** {ay_start}-{str(ay_end)[-2:]}")
            
        st.markdown("---")
        st.markdown("### Python Code Implementation")
        st.code("""
# Program to determine Assessment Year from a given Previous Year
def get_assessment_year(previous_year_start):
    py_end = previous_year_start + 1
    ay_start = py_end
    ay_end = ay_start + 1
    
    py_str = f"{previous_year_start}-{str(py_end)[-2:]}"
    ay_str = f"{ay_start}-{str(ay_end)[-2:]}"
    return py_str, ay_str

py, ay = get_assessment_year(2025)
print(f"Previous Year: {py}")
print(f"Assessment Year: {ay}")
        """, language="python")
        st.markdown("""
        **Line-by-Line Code Explanation:**
        1. `def get_assessment_year(previous_year_start):` — Defines a function taking the starting year of the Previous Year.
        2. `py_end = previous_year_start + 1` — Calculates the ending year of the financial period (e.g., 2025 + 1 = 2026).
        3. `ay_start = py_end` — Assessment Year starts when the Previous Year ends (2026).
        4. `ay_end = ay_start + 1` — Assessment Year ends in the following calendar year (2027).
        5. `py_str` & `ay_str` — Formats strings into financial year formats (`"2025-26"` and `"2026-27"`).
        6. `return` — Outputs the computed strings.
        """)
        
    with tab4:
        st.markdown("### Ask Your Teacher (Q&A)")
        user_q = st.text_input("Ask a question about Previous Year or Assessment Year:")
        if user_q:
            if "exception" in user_q.lower():
                st.write("**Teacher's Answer:** Yes! Normally income is taxed in the next year (Assessment Year), but in special cases like a person leaving India permanently during the financial year, tax can be collected in the same year to prevent tax evasion.")
            else:
                st.write(f"**Teacher's Answer:** That is a great question regarding '{user_q}'. Remember: **Previous Year** is when you earn money, and **Assessment Year** is when the government taxes it!")
                
    with tab5:
        st.markdown("### Practice Exercise")
        st.write("If a company sets up its business on 1st November 2025 and closes its accounts on 31st March 2026, what is its first Previous Year?")
        ans = st.radio("Select your answer:", [
            "1st April 2025 to 31st March 2026",
            "1st November 2025 to 31st March 2026",
            "1st April 2025 to 31st March 2027"
        ])
        if st.button("Check Answer"):
            if "1st November 2025" in ans:
                st.success("🎉 Correct! For a newly set-up business, the first previous year begins from the date of setting up the business and ends on 31st March.")
            else:
                st.error("❌ Incorrect. Remember that for a new business, the previous year starts on the date business commences.")
                
    with tab6:
        st.markdown("### Revision Notes & Key Formulas")
        st.markdown("""
        - **Previous Year [Section 3]:** Financial year of income earning.
        - **Assessment Year [Section 2(9)]:** Financial year of tax assessment.
        - **General Rule:** PY $\rightarrow$ AY (e.g., PY 2025-26 $\rightarrow$ AY 2026-27).
        - **First PY of New Business:** Starts from date of setting up business and ends on 31st March.
        """)
