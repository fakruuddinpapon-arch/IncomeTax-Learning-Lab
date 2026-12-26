import streamlit as st

def render():
    st.markdown("""
    <div style="background: linear-gradient(135deg, #075B43 0%, #087F5B 100%); padding: 2.5rem; border-radius: 0.75rem; color: white; margin-bottom: 2rem;">
        <h1 style="color: white; margin: 0; font-size: 2.2rem;">Enterprise Tax Intelligence Hub</h1>
        <p style="color: #DDF4E9; font-size: 1.1rem; margin-top: 0.5rem;">Banaras Hindu University (BHU) B.Com Honours Portfolio & Taxation Lab</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">Syllabus Coverage</div>
            <div class="metric-value">4 Units</div>
            <div style="font-size: 0.8rem; color: #16865D; margin-top: 0.25rem;">● 100% Complete</div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">Tax Calculators</div>
            <div class="metric-value">15+</div>
            <div style="font-size: 0.8rem; color: #16865D; margin-top: 0.25rem;">● Active & Tested</div>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">Assessment Year</div>
            <div class="metric-value">2026-27</div>
            <div style="font-size: 0.8rem; color: #727B76; margin-top: 0.25rem;">Current Tax Cycle</div>
        </div>
        """, unsafe_allow_html=True)
    with col4:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">Platform Status</div>
            <div class="metric-value">Secure</div>
            <div style="font-size: 0.8rem; color: #16865D; margin-top: 0.25rem;">● Enterprise Grade</div>
        </div>
        """, unsafe_allow_html=True)
        
    st.markdown("### 🚀 Quick Navigation & Enterprise Modules")
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("""
        <div style="background: white; padding: 1.5rem; border-radius: 0.5rem; border: 1px solid #E4E9E3; margin-bottom: 1rem;">
            <h3 style="color: #087F5B; margin-top: 0;">📚 Academic Curriculum (Units I - IV)</h3>
            <p style="color: #727B76;">Access comprehensive Level 1 academic theory, Level 2 university exam shortcut notes, 2/5/10-mark questions, and Python calculation models.</p>
        </div>
        """, unsafe_allow_html=True)
    with c2:
        st.markdown("""
        <div style="background: white; padding: 1.5rem; border-radius: 0.5rem; border: 1px solid #E4E9E3; margin-bottom: 1rem;">
            <h3 style="color: #087F5B; margin-top: 0;">📊 Executive Analytics & Portfolios</h3>
            <p style="color: #727B76;">Explore interactive regime comparison curves, Pandas taxpayer analytics databases, tax jurisprudence masterclasses, and visual compliance infographics.</p>
        </div>
        """, unsafe_allow_html=True)
