import streamlit as st

def inject_enterprise_theme():
    """
    Injects enterprise SaaS styling with Emerald Green, Warm Ivory, and Graphite palette.
    """
    st.markdown("""
    <style>
        /* Global & Background */
        .stApp {
            background-color: #F7F8F3;
            color: #242B2A;
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
        }
        
        /* Sidebar Styling */
        [data-testid="stSidebar"] {
            background-color: #F1F0E8;
            border-right: 1px solid #E4E9E3;
        }
        
        /* Typography */
        h1, h2, h3, h4 {
            color: #242B2A;
            font-weight: 700;
        }
        
        /* KPI Cards */
        .metric-card {
            background-color: #FFFFFF;
            border: 1px solid #E4E9E3;
            padding: 1.25rem;
            border-radius: 0.5rem;
            box-shadow: 0 1px 3px rgba(0,0,0,0.05);
            margin-bottom: 1rem;
        }
        .metric-value {
            font-size: 1.8rem;
            font-weight: 700;
            color: #087F5B;
        }
        .metric-label {
            font-size: 0.9rem;
            color: #727B76;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }
        
        /* Custom Buttons */
        .stButton>button {
            background-color: #087F5B;
            color: #FFFFFF;
            border: none;
            border-radius: 0.375rem;
            padding: 0.5rem 1rem;
            font-weight: 600;
            transition: background-color 0.2s;
        }
        .stButton>button:hover {
            background-color: #075B43;
            color: #FFFFFF;
        }
        
        /* Tabs */
        .stTabs [data-baseweb="tab-list"] {
            gap: 8px;
            background-color: #F1F0E8;
            padding: 6px;
            border-radius: 0.5rem;
        }
        .stTabs [data-baseweb="tab"] {
            background-color: transparent;
            border-radius: 0.375rem;
            color: #242B2A;
            font-weight: 600;
        }
        .stTabs [aria-selected="true"] {
            background-color: #FFFFFF !important;
            color: #087F5B !important;
            box-shadow: 0 1px 2px rgba(0,0,0,0.05);
        }
    </style>
    """, unsafe_call_html=True if hasattr(st, "unsafe_call_html") else False) # fallback for safety
