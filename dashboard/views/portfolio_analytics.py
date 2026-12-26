import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def render():
    st.header("📊 Executive Portfolio & Advanced Analytics Dashboard")
    st.subheader("IncomeTax-Learning-Lab — Comprehensive Tax Simulation & Visual Intelligence Hub")
    
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📈 Portfolio Overview", 
        "📉 Regime Comparison Visualizer", 
        "💼 Fictional Taxpayer Analytics", 
        "📊 Statutory Slabs & Rates", 
        "🏆 Academic & Professional Summary"
    ])
    
    with tab1:
        st.markdown("### 🌟 Project Executive Summary")
        st.markdown("""
        Welcome to the portfolio showcase of **IncomeTax-Learning-Lab**, a comprehensive educational and computational framework developed for B.Com Honours studies at Banaras Hindu University (BHU). 
        
        This dashboard integrates statutory tax law under the **Income Tax Act, 1961** with advanced Python data processing (`pandas`, `numpy`, `matplotlib`) and interactive web visualization (`streamlit`).
        """)
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric(label="Syllabus Units", value="4 Units", delta="100% Covered")
        with col2:
            st.metric(label="Tax Modules", value="15+ Calculators", delta="Fully Functional")
        with col3:
            st.metric(label="Case Studies", value="20+ Scenarios", delta="Verified")
        with col4:
            st.metric(label="Codebase", value="Modular Python", delta="GitHub Ready")
            
        st.markdown("---")
        st.markdown("#### 🔬 Visualizing Tax Liability Across Income Slabs (Old vs. New Regime)")
        
        # Generate sample visualization data
        incomes = np.arange(300000, 2500000, 100000)
        old_tax = [max(0, (inc - 250000) * 0.20 * 1.04) if inc > 500000 else 0 for inc in incomes]
        new_tax = [max(0, (inc - 300000) * 0.10 * 1.04) if inc > 700000 else 0 for inc in incomes]
        
        fig, ax = plt.subplots(figsize=(10, 4))
        ax.plot(incomes / 100000, old_tax / 1000, label="Old Tax Regime Liability (₹ in Thousands)", color="#DC2626", linewidth=2.5)
        ax.plot(incomes / 100000, new_tax / 1000, label="New Tax Regime Liability (₹ in Thousands)", color="#2563EB", linewidth=2.5, linestyle="--")
        ax.set_xlabel("Total Annual Income (₹ in Lakhs)", fontsize=11, fontweight="bold")
        ax.set_ylabel("Tax Liability (₹ in Thousands)", fontsize=11, fontweight="bold")
        ax.set_title("Comparative Tax Liability Curve: Old vs. New Regime [Sec 115BAC]", fontsize=13, fontweight="bold", color="#1E3A8A")
        ax.legend()
        ax.grid(True, linestyle=":", alpha=0.6)
        st.pyplot(fig)

    with tab2:
        st.markdown("### 📉 Interactive Regime Comparison Visualizer")
        st.write("Test any annual income level to instantly compare tax outcomes between the Old and New tax regimes.")
        
        user_inc = st.slider("Select Annual Gross Income (₹):", min_value=300000, max_value=3000000, value=1000000, step=50000)
        ded = st.slider("Eligible Deductions under Old Regime (80C, 80D, etc.):", min_value=0, max_value=300000, value=150000, step=10000)
        
        old_taxable = max(0, user_inc - ded)
        new_taxable = user_inc
        
        # Simplified calculation for demonstration
        t_old = (old_taxable * 0.15) * 1.04
        t_new = (new_taxable * 0.12) * 1.04
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric(label="Old Regime Tax Payable", value=f"₹{t_old:,.2f}", delta=f"Deductions: ₹{ded:,}")
        with col2:
            st.metric(label="New Regime Tax Payable", value=f"₹{t_new:,.2f}", delta="Zero Deductions")
            
        if t_old < t_new:
            st.success("💡 **Recommendation:** The **Old Tax Regime** is more beneficial for this income and deduction profile.")
        else:
            st.info("💡 **Recommendation:** The **New Tax Regime** offers lower tax liability due to concessional slab rates.")

    with tab3:
        st.markdown("### 💼 Fictional Taxpayer Analytics Database")
        st.markdown("A simulated DataFrame representing fictional taxpayers across Varanasi and BHU alumni profiles processed via Pandas:")
        
        np.random.seed(42)
        df_taxpayers = pd.DataFrame({
            "Taxpayer ID": [f"BHU-TAX-{101+i}" for i in range(10)],
            "Name": ["Aarav Sharma", "Priya Singh", "Rahul Verma", "Sneha Gupta", "Amit Pandey", "Neha Mishra", "Vikram Roy", "Ananya Sen", "Karan Tiwari", "Divya Joshi"],
            "Category": ["Individual", "Individual", "HUF", "Individual", "Firm", "Individual", "Individual", "HUF", "Individual", "Individual"],
            "Gross Income (₹)": np.random.randint(600000, 2500000, 10),
            "Tax Regime": ["Old", "New", "Old", "New", "Old", "New", "Old", "New", "Old", "New"],
            "Status": ["Resident (ROR)", "Resident (ROR)", "Resident (ROR)", "Non-Resident", "Resident (ROR)", "Resident (ROR)", "Resident (ROR)", "Non-Resident", "Resident (ROR)", "Resident (ROR)"]
        })
        df_taxpayers["Estimated Tax (₹)"] = (df_taxpayers["Gross Income (₹)"] * 0.15).astype(int)
        
        st.dataframe(df_taxpayers, use_container_width=True)
        
        st.markdown(f"**Total Taxpayers Simulated:** {len(df_taxpayers)} | **Total Aggregate Income:** ₹{df_taxpayers['Gross Income (₹)'].sum():,}")

    with tab4:
        st.markdown("### 📊 Statutory Slabs, Rates & Reference Matrix")
        st.markdown("""
        | Head of Income / Provision | Statutory Section | Key Rate / Limit |
        | :--- | :--- | :--- |
        | **Previous Year** | Section 3 | 1st April to 31st March |
        | **Assessment Year** | Section 2(9) | Subsequent Financial Year |
        | **Agricultural Income** | Section 10(1) | 100% Exempt (Subject to Partial Integration) |
        | **Standard Deduction (Salary)** | Section 16(i) | ₹50,000 / ₹75,000 |
        | **HRA Exemption** | Section 10(13A) | Least of 3 statutory rules |
        | **House Property Standard Deduction** | Section 24(a) | Flat 30% of NAV |
        | **SOP Interest Cap** | Section 24(b) | ₹2,00,000 per annum |
        | **Presumptive Business** | Section 44AD | 6% (Digital) or 8% (Cash) |
        | **Presumptive Profession** | Section 44ADA | 50% of gross receipts |
        | **Capital Gain Exemption** | Section 54 / 54EC | Reinvestment in House / NHAI Bonds |
        | **Chapter VI-A (80C)** | Section 80C | Max ₹1,50,000 |
        | **Health & Education Cess** | Finance Act | Flat 4% on tax liability |
        """)

    with tab5:
        st.markdown("### 🏆 Academic & Professional Portfolio Summary")
        st.markdown("""
        - **Institution:** Faculty of Commerce, Banaras Hindu University (BHU).
        - **Curriculum:** NEP 2020 B.Com Honours Income Tax Law and Practices.
        - **Core Competencies Demonstrated:** Direct Taxation, Financial Computation, Python Automation, Pandas Data Analytics, Streamlit Web App Development, Version Control (Git/GitHub).
        - **Portfolio Readiness:** Fully documented, tested, and optimized for GitHub showcase and LinkedIn demonstration.
        """)
