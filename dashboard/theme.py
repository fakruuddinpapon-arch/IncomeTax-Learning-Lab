import streamlit as st

def inject_enterprise_theme():
    """
    Injects an ultra-premium enterprise SaaS theme with Emerald Green, Warm Ivory,
    and Graphite palette, glassmorphism, gradient accents, and smooth micro-interactions.
    """
    st.markdown("""
    <style>
    /* ===========================================
       PREMIUM ENTERPRISE DESIGN SYSTEM
       Palette: Emerald Green (#087F5B), Warm Ivory (#F1F0E8), Graphite (#242B2A)
       ============================================ */
    
    /* Global App Background with subtle gradient */
    .stApp {
        background: linear-gradient(135deg, #F7F8F3 0%, #EDF2EA 100%) fixed;
        background-color: #F7F8F3;
        color: #242B2A;
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    }
    
    /* Sidebar Styling with glassmorphism */
    [data-testid="stSidebar"] {
        background: rgba(241, 240, 232, 0.85);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border-right: 1px solid rgba(36, 43, 42, 0.1);
    }
    
    /* Typography Hierarchy */
    h1, h2, h3, h4 {
        color: #242B2A;
        font-weight: 700;
        letter-spacing: -0.02em;
    }
    h1 { font-size: 2rem; margin-top: 0.5rem; }
    h2 { font-size: 1.4rem; margin-top: 1.5rem; }
    h3 { font-size: 1.1rem; margin-top: 1rem; }
    
    /* KPI Metric Cards - premium glass + gradient border */
    .metric-card {
        background: rgba(255, 255, 255, 0.85);
        backdrop-filter: blur(8px);
        border: 1px solid rgba(228, 233, 227, 0.8);
        padding: 1.25rem;
        border-radius: 0.75rem;
        box-shadow: 0 8px 24px rgba(36, 43, 42, 0.06);
        margin-bottom: 1rem;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        position: relative;
        overflow: hidden;
    }
    .metric-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 12px 28px rgba(36, 43, 42, 0.1);
    }
    .metric-card::before {
        content: "";
        position: absolute;
        top: 0; left: 0; right: 0; height: 4px;
        background: linear-gradient(90deg, #087F5B, #35B88A);
        border-radius: 0.75rem 0.75rem 0 0;
    }
    .metric-value {
        font-size: 1.9rem;
        font-weight: 800;
        color: #087F5B;
        text-shadow: 0 1px 2px rgba(8, 127, 91, 0.15);
    }
    .metric-label {
        font-size: 0.8rem;
        color: #727B76;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        font-weight: 600;
    }
    
    /* Custom Buttons with subtle glow */
    .stButton>button {
        background: linear-gradient(135deg, #087F5B, #075B43);
        color: #FFFFFF;
        border: none;
        border-radius: 0.5rem;
        padding: 0.55rem 1.25rem;
        font-weight: 700;
        box-shadow: 0 4px 14px rgba(8, 127, 91, 0.3);
        transition: all 0.25s ease;
    }
    .stButton>button:hover {
        background: linear-gradient(135deg, #35B88A, #087F5B);
        transform: translateY(-1px);
        box-shadow: 0 6px 18px rgba(8, 127, 91, 0.4);
    }
    
    /* Tabs - soft pill container */
    .stTabs [data-baseweb="tab-list"] {
        gap: 6px;
        background: rgba(241, 240, 232, 0.6);
        padding: 5px;
        border-radius: 0.75rem;
        backdrop-filter: blur(8px);
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 0.5rem;
        color: #242B2A;
        font-weight: 600;
        padding: 0.5rem 1.1rem;
        transition: all 0.25s ease;
    }
    .stTabs [aria-selected="true"] {
        background-color: #FFFFFF !important;
        color: #087F5B !important;
        box-shadow: 0 2px 6px rgba(36,43,42,0.08);
    }
    
    /* Elegant Dataframe / table styling */
    .stDataFrame, .stDataFrame tbody tr {
        border-radius: 0.5rem;
        border-collapse: collapse;
        overflow: hidden;
    }
    .stDataFrame tbody tr {
        transition: background 0.2s;
    }
    .stDataFrame tbody tr:hover {
        background: rgba(8, 127, 91, 0.05);
    }
    
    /* Custom progress bars with gradient */
    .stProgress .stProgress-bar {
        background: linear-gradient(90deg, #087F5B, #35B88A) !important;
    }
    
    /* Section headers with emerald accent underline */
    .section-header {
        border-left: 4px solid #087F5B;
        background: linear-gradient(90deg, rgba(8,127,91,0.08), transparent);
        padding: 0.5rem 1rem;
        border-radius: 0 0.5rem 0.5rem 0;
        margin-bottom: 1.5rem;
    }
    </style>
    """, unsafe_allow_html=True)
