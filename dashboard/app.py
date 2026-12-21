import streamlit as st

st.set_page_config(
    page_title="IncomeTax-Learning-Lab | BHU B.Com Portfolio",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Professional Styling & CSS Injection
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1E3A8A;
        font-weight: 700;
        margin-bottom: 0rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #4B5563;
        margin-bottom: 2rem;
    }
    .card {
        background-color: #F8FAFC;
        padding: 1.5rem;
        border-radius: 0.5rem;
        border-left: 5px solid #1E3A8A;
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<p class="main-header">🏛️ IncomeTax-Learning-Lab</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Faculty of Commerce | Banaras Hindu University (BHU) — B.Com Honours Digital Classroom & Portfolio</p>', unsafe_allow_html=True)

st.markdown("""
### Welcome to Your Professional Tax Laboratory

This application functions as your **personal digital Income Tax professor**, examination preparation assistant, and GitHub portfolio showcase. 

#### 🧭 Platform Navigation:
- **Sidebar:** Select between **Unit I (Basic Concepts)** and **Unit II (Salary & House Property)**.
- **Level 1:** Comprehensive academic theory and statutory provisions under the Income Tax Act, 1961.
- **Level 2:** University examination shortcut notes, 2/5/10-mark questions, and key formulas.
- **Python Calculators:** Automated computational models with line-by-line code breakdowns.
- **Interactive Tools:** Q&A teacher interface, practice exercises, and revision checklists.

---
*Select a unit and topic from the sidebar to begin your interactive learning session.*
""")
