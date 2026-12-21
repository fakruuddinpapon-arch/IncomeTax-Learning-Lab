import streamlit as st

def render():
    st.header("Unit I: Basic Concepts of Income Tax")
    st.subheader("Topic 1: Previous Year and Assessment Year")
    
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "📖 Level 1: Complete Understanding", 
        "📝 Level 2: Exam Revision & Notes", 
        "🧮 Numerical & Python", 
        "❓ Ask Teacher", 
        "✍️ Practice Exercise", 
        "🔍 Revision Checklist"
    ])
    
    with tab1:
        st.markdown("### Level 1: Complete Academic Understanding")
        st.markdown("""
        #### 1. Introduction and Legal Framework
        In the Indian tax system, income earned during a specific period is not taxed in the same period; rather, it is computed, assessed, and taxed in the subsequent period under the Income Tax Act, 1961.
        
        #### 2. Statutory Definitions
        * **Previous Year (Section 3):** 
          - *Definition:* The financial year immediately preceding the assessment year.
          - *Meaning:* The financial period (1st April to 31st March) during which income is actually earned.
        * **Assessment Year [Section 2(9)]:** 
          - *Definition:* The period of 12 months commencing on 1st April every year and ending on 31st March of the next year.
          - *Meaning:* The year in which income earned in the previous year is evaluated, computed, and taxed.
        
        #### 3. General Rule and Universal Principle
        - **The Rule:** Income earned in the Previous Year (e.g., 2025–26) is charged to tax in the immediately following Assessment Year (e.g., 2026–27).
        - **Rationale:** Total taxable income can only be determined after the earning financial year concludes on 31st March.
        
        #### 4. Exceptions to the General Rule (Assessment in Same Previous Year)
        1. **Income of non-residents leaving India (Section 174)**
        2. **AOP / BOI formed for a short event (Section 174A)**
        3. **Persons transferring assets to avoid tax (Section 175)**
        4. **Discontinued Business (Section 176)**
        
        #### 5. Case Study & Calculation
        - **Taxpayer:** Mr. Amit Sharma (Varanasi)
        - **Earnings:** ₹12,00,000 between 1st April 2025 and 31st March 2026.
        - **Previous Year:** 2025–26
        - **Assessment Year:** 2026–27
        """)
        
    with tab2:
        st.markdown("### Level 2: Exam Shortcut & Quick Revision")
        st.markdown("""
        #### 1. Key Definitions to Memorize
        - **Previous Year (Sec 3):** Financial year of earning.
        - **Assessment Year [Sec 2(9)]:** Financial year of tax assessment.
        
        #### 2. University Examination Answers by Marks
        * **2-Mark Short Question:**
          * *Q:* Define Previous Year.
          * *Answer:* Under Section 3, the Previous Year is the financial year (1st April to 31st March) immediately preceding the Assessment Year in which income is earned.
        * **5-Mark Short Answer:**
          * *Q:* Distinguish between Previous Year and Assessment Year.
          * *Answer:* Previous Year is the year of earning income, whereas Assessment Year is the year of assessing and taxing it. Both span 12 months consecutively.
        * **10-Mark Detailed Essay Question:**
          * *Q:* Explain Previous Year and Assessment Year along with exceptions.
          * *Answer Structure:* (1) Introduction, (2) Definitions (Sec 3 & 2(9)), (3) General Rule, (4) Statutory Exceptions (Sec 174, 174A, 175, 176), (5) Conclusion.
        """)
        
    with tab3:
        st.markdown("### Numerical Example & Python Implementation")
        st.write("**Scenario:** Mr. Amit earns ₹12,00,000 in PY 2025–26.")
        
        col1, col2 = st.columns(2)
        with col1:
            st.info("**Calculation Logic:**\n- Earning Period: 2025-26 (Previous Year)\n- Assessment Period: 2026-27 (Assessment Year)")
        with col2:
            py_start = st.number_input("Enter Previous Year Start Year:", value=2025, step=1)
            py_end = py_start + 1
            ay_start = py_end
            ay_end = ay_start + 1
            st.success(f"**Previous Year:** {py_start}-{str(py_end)[-2:]}\n\n**Assessment Year:** {ay_start}-{str(ay_end)[-2:]}")
            
        st.markdown("---")
        st.markdown("### Python Code Implementation & Explanation")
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
        **Line-by-Line Explanation:**
        1. `def get_assessment_year(...)`: Defines a reusable function taking the starting year of the Previous Year.
        2. `py_end = previous_year_start + 1`: Computes the financial year end (2025 + 1 = 2026).
        3. `ay_start = py_end`: Assessment Year starts in the calendar year the Previous Year ends (2026).
        4. `ay_end = ay_start + 1`: Assessment Year ends in 2027.
        5. `py_str` & `ay_str`: Formats into standard Indian financial year strings (`"2025-26"` and `"2026-27"`).
        """)
        
    with tab4:
        st.markdown("### Ask Your Teacher (Q&A)")
        user_q = st.text_input("Ask a question about Previous Year or Assessment Year:")
        if user_q:
            if "exception" in user_q.lower():
                st.write("**Teacher's Answer:** The main exceptions occur when individuals leave India permanently (Sec 174) or close down a business (Sec 176) to prevent tax evasion.")
            else:
                st.write(f"**Teacher's Answer:** Excellent question regarding '{user_q}'. Remember that the Previous Year is when you earn money, and the Assessment Year is when the tax authorities compute and levy tax on it!")
                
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
                st.error("❌ Incorrect. For a new business, the previous year starts on the date business commences.")
                
    with tab6:
        st.markdown("### Revision Checklist & Quick Formulas")
        st.markdown("""
        - **Previous Year (Section 3):** Financial year of income earning.
        - **Assessment Year [Section 2(9)]:** Financial year of tax assessment.
        - **General Rule:** PY $\rightarrow$ AY (e.g., PY 2025-26 $\rightarrow$ AY 2026-27).
        - **Exceptions:** Sections 174, 174A, 175, 176.
        """)
