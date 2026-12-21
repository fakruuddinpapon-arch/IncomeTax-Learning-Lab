import streamlit as st
from views import unit1_topic1

st.set_page_config(
    page_title="IncomeTax-Learning-Lab",
    page_icon="🏛️",
    layout="wide"
)

st.sidebar.title("🏛️ IncomeTax-Learning-Lab")
st.sidebar.markdown("**BHU B.Com Honours**")
st.sidebar.markdown("---")

unit = st.sidebar.selectbox("Select Unit", [
    "Unit I: Basic Concepts of Income Tax",
    "Unit II: Salary & House Property",
    "Unit III: Capital Gains & Other Sources",
    "Unit IV: Tax Administration"
])

if "Unit I" in unit:
    topic = st.sidebar.selectbox("Select Topic", [
        "1. Previous Year and Assessment Year",
        "2. Income, Assessee and Persons (Coming Soon)",
        "3. Agricultural Income (Coming Soon)"
    ])
    
    if "Previous Year" in topic:
        unit1_topic1.render()
    else:
        st.title(topic)
        st.info("🚧 This lesson is next on our roadmap! Complete Topic 1 first, then we will build this topic.")
else:
    st.title(unit)
    st.info("🚧 Lessons for this unit will be unlocked as we progress through our syllabus.")
