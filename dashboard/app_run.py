import streamlit as st
from theme import inject_enterprise_theme
from views import enterprise_home
from views import unit1_topic1, unit1_topic2, unit1_topic3, unit1_topics4_5, unit1_topics6_7, unit1_topics8_9_10
from views import unit2_topic1, unit2_topic2, unit2_topic3, unit2_topic4, unit2_topic5
from views import unit3_topic1, unit3_topic2, unit3_topic3, unit3_topics4_5_6, unit3_topics7_8_9
from views import unit4_topic1, unit4_topic2, infographic_hub, advanced_education, portfolio_analytics

st.set_page_config(
    page_title="IncomeTax-Learning-Lab | Enterprise Tax Hub",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Inject Enterprise SaaS Theme
inject_enterprise_theme()

st.sidebar.title("🏛️ Tax-Learning-Lab")
st.sidebar.markdown("**BHU B.Com Honours SaaS**")
st.sidebar.markdown("---")

nav_mode = st.sidebar.radio("Navigation", ["Home / Overview", "Curriculum Lab", "Analytics Hub"])

if nav_mode == "Home / Overview":
    enterprise_home.render()

elif nav_mode == "Curriculum Lab":
    unit = st.sidebar.selectbox("Select Unit", [
        "Unit I: Basic Concepts of Income Tax",
        "Unit II: Salary & House Property",
        "Unit III: Capital Gains & Other Sources",
        "Unit IV: Tax Administration"
    ])

    if "Unit I" in unit:
        topic = st.sidebar.selectbox("Select Topic", [
            "1. Previous Year and Assessment Year",
            "2. Income, Assessee and Persons",
            "3. Incomes and Agricultural Income",
            "4 & 5. Computation & Exempted Incomes",
            "6 & 7. Tax Planning, Evasion & Management",
            "8, 9 & 10. Residential Status & Incidence"
        ])
        
        if "Previous Year" in topic:
            unit1_topic1.render()
        elif "Income, Assessee" in topic:
            unit1_topic2.render()
        elif "Agricultural Income" in topic:
            unit1_topic3.render()
        elif "Computation & Exempted" in topic:
            unit1_topics4_5.render()
        elif "Tax Planning, Evasion" in topic:
            unit1_topics6_7.render()
        elif "Residential Status" in topic:
            unit1_topics8_9_10.render()
        else:
            st.title(topic)
            st.info("🚧 This lesson is next on our roadmap!")

    elif "Unit II" in unit:
        topic = st.sidebar.selectbox("Select Topic", [
            "1. Basic Concepts of Salary & Computations",
            "2. Allowances and Perquisites under Salary",
            "3. Income from House Property & Computations",
            "4. PGBP & Presumptive Taxation",
            "5. Depreciation Allowance [Section 32]"
        ])
        
        if "Basic Concepts of Salary" in topic:
            unit2_topic1.render()
        elif "Allowances and Perquisites" in topic:
            unit2_topic2.render()
        elif "Income from House Property" in topic:
            unit2_topic3.render()
        elif "PGBP & Presumptive" in topic:
            unit2_topic4.render()
        elif "Depreciation Allowance" in topic:
            unit2_topic5.render()
        else:
            st.title(topic)
            st.info("🚧 This lesson is next on our roadmap!")

    elif "Unit III" in unit:
        topic = st.sidebar.selectbox("Select Topic", [
            "1. Capital Gains – Basic Concepts & Computation",
            "2. Capital Gains Exemptions [Sec 54, 54EC, 54F]",
            "3. Income from Other Sources [Sec 56-59]",
            "4, 5 & 6. Clubbing of Income & Deductions",
            "7, 8 & 9. New vs Old Tax Regime & Liability"
        ])
        
        if "Capital Gains – Basic Concepts" in topic:
            unit3_topic1.render()
        elif "Capital Gains Exemptions" in topic:
            unit3_topic2.render()
        elif "Income from Other Sources" in topic:
            unit3_topic3.render()
        elif "Clubbing of Income & Deductions" in topic:
            unit3_topics4_5_6.render()
        elif "New vs Old Tax Regime" in topic:
            unit3_topics7_8_9.render()
        else:
            st.title(topic)
            st.info("🚧 This lesson is next on our roadmap!")

    elif "Unit IV" in unit:
        topic = st.sidebar.selectbox("Select Topic", [
            "1. Assessment of Hindu Undivided Families (HUF)",
            "2. Advance Tax & Assessment Procedures",
            "3. Infographic Masterclass & Exam Hub",
            "4. Advanced Tax Jurisprudence & Case Studies"
        ])
        
        if "Assessment of Hindu Undivided Families" in topic:
            unit4_topic1.render()
        elif "Advance Tax & Assessment" in topic:
            unit4_topic2.render()
        elif "Infographic Masterclass" in topic:
            infographic_hub.render()
        elif "Advanced Tax Jurisprudence" in topic:
            advanced_education.render()
        else:
            st.title(topic)
            st.info("🚧 This lesson is next on our roadmap!")

else:
    # Analytics Hub Mode
    portfolio_analytics.render()

