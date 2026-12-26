import streamlit as st

def render():
    st.markdown("""
    <style>
    /* Animated gradient hero */
    .hero-banner {
        background: linear-gradient(120deg, #075B43 0%, #087F5B 40%, #35B88A 100%);
        padding: 2.5rem;
        border-radius: 0.75rem;
        color: white;
        margin-bottom: 2rem;
        position: relative;
        overflow: hidden;
        box-shadow: 0 10px 30px rgba(8, 127, 91, 0.25);
    }
    .hero-banner::after {
        content: "";
        position: absolute;
        top: -50%; left: -50%;
        width: 200%; height: 200%;
        background: radial-gradient(circle at center, rgba(255,255,255,0.2) 0%, transparent 70%);
        animation: heroSpin 12s linear infinite;
    }
    @keyframes heroSpin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    .hero-title { font-size: 2.2rem; font-weight: 800; margin: 0; color: #FFFFFF; }
    .hero-sub { font-size: 1.1rem; color: #DDF4E9; margin: 0.5rem 0 0; }
    .hero-badges { margin-top: 1.5rem; display: flex; gap: 0.5rem; flex-wrap: wrap; }
    .hero-badge {
        background: rgba(255, 255, 255, 0.15);
        border: 1px solid rgba(255, 255, 255, 0.3);
        border-radius: 1rem;
        padding: 0.25rem 0.8rem;
        font-size: 0.8rem;
        color: #FFFFFF;
    }
    .module-card {
        background: rgba(255, 255, 255, 0.92);
        border: 1px solid #E4E9E3;
        padding: 1.5rem;
        border-radius: 0.75rem;
        margin-bottom: 1rem;
        box-shadow: 0 4px 14px rgba(36, 43, 42, 0.06);
        transition: transform 0.25s ease, box-shadow 0.25s ease;
    }
    .module-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 10px 24px rgba(36, 43, 42, 0.12);
    }
    .module-title {
        color: #087F5B;
        font-weight: 700;
        font-size: 1.1rem;
        margin: 0 0 0.5rem;
    }
    .metric-card {
        background: rgba(255, 255, 255, 0.85);
        backdrop-filter: blur(8px);
        border: 1px solid rgba(228, 233, 227, 0.8);
        padding: 1.25rem;
        border-radius: 0.75rem;
        box-shadow: 0 8px 24px rgba(36, 43, 42, 0.06);
        margin-bottom: 1rem;
    }
    .metric-value {
        font-size: 1.8rem;
        font-weight: 800;
        color: #087F5B;
    }
    .metric-label {
        font-size: 0.8rem;
        color: #727B76;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        font-weight: 600;
    }
    </style>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="hero-banner">
        <h1 class="hero-title">Enterprise Tax Intelligence Hub</h1>
        <p class="hero-sub">Banaras Hindu University (BHU) B.Com Honours Portfolio & Taxation Lab</p>
        <div class="hero-badges">
            <span class="hero-badge">4 Units • 100% Covered</span>
            <span class="hero-badge">15+ Tax Calculators</span>
            <span class="hero-badge">Assessment Year 2026-27</span>
            <span class="hero-badge">Enterprise Grade</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    metrics = [
        ("Syllabus Coverage", "4 Units", "100% Complete"),
        ("Tax Calculators", "15+", "Active & Tested"),
        ("Assessment Year", "2026-27", "Current Tax Cycle"),
        ("Platform Status", "Secure", "Enterprise Grade")
    ]
    for i, (label, value, status) in enumerate(metrics):
        with [col1, col2, col3, col4][i]:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">{label}</div>
                <div class="metric-value">{value}</div>
                <div style="font-size: 0.8rem; color: #16865D; margin-top: 0.25rem;">● {status}</div>
            </div>
            """, unsafe_allow_html=True)
        
    st.markdown("### 🚀 Quick Navigation & Enterprise Modules")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="module-card">
            <h3 class="module-title">📚 Academic Curriculum (Units I - IV)</h3>
            <p style="color: #727B76;">Access comprehensive Level 1 academic theory, Level 2 university exam shortcut notes, 2/5/10-mark questions, and Python calculation models.</p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="module-card">
            <h3 class="module-title">📊 Executive Analytics & Portfolios</h3>
            <p style="color: #727B76;">Explore interactive regime comparison curves, Pandas taxpayer analytics databases, tax jurisprudence masterclasses, and visual compliance infographics.</p>
        </div>
        """, unsafe_allow_html=True)
