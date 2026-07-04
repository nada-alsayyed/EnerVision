from pathlib import Path
import base64
import streamlit as st

# Correct logo path
LOGO_PATH = Path(__file__).parent.parent / "assets" / "logo.png"


# Load logo as Base64 for correct HTML rendering
def load_logo_base64(path: Path):
    if not path.exists():
        return ""
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()


def enervision_setup(page_title: str):
    """
    Call at the top of every page.
    - Page configuration
    - Remove Streamlit header & padding
    - Insert fixed logo at top-left
    - Apply dark theme styling
    """

    st.set_page_config(
        page_title=page_title,
        page_icon=str(LOGO_PATH) if LOGO_PATH.exists() else "💡",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    # Load Base64 logo
    logo_b64 = load_logo_base64(LOGO_PATH)
    
    st.markdown("""
    <style>

        header[data-testid="stHeader"] {
            height: 0px !important;
            background: transparent !important;
            box-shadow: none !important;
        }

        /* Space adjustments */
        div[data-testid="stAppViewContainer"] > .main {
            padding-top: 0 !important;
            margin-top: 0 !important;
        }
        .block-container {
            padding-top: 12px !important;
            margin-top: 0 !important;
        }

    </style>
    """, unsafe_allow_html=True)


    # TOP-RIGHT LOGO
    st.markdown(f"""
    <style>
        #global-fixed-logo {{
            position: fixed;
            top: 12px;
            right: 18px;
            z-index: 999999;
            display: flex;
            align-items: center;
            gap: 10px;
        }}

        #global-fixed-logo img {{
            height: 40px;
            width: auto;
        }}

        #global-fixed-logo span {{
            font-size: 22px;
            font-weight: 700;
            color: #3A8BFF;
            font-family: "Segoe UI", sans-serif;
        }}
    </style>

    <div id="global-fixed-logo">
        <img src="data:image/png;base64,{logo_b64}">
        <span>EnerVision</span>
    </div>
    """, unsafe_allow_html=True)

    # GLOBAL APP STYLING
    st.markdown("""
    <style>
        .enervision-card {
            background-color: #0B1120;
            padding: 20px;
            border-radius: 12px;
            border: 1px solid #1F2937;
            color: #E5E7EB;
            box-shadow: 0 0 18px rgba(0,0,0,0.6);
        }

        .enervision-metric-label {
            font-size: 14px;
            font-weight: 600;
            color: #9CA3AF;
        }

        .enervision-metric-value {
            font-size: 26px;
            font-weight: 700;
            color: #3A8BFF;
        }

        h1, h2, h3, h4 {
            color: #E5E7EB !important;
        }
    </style>
    """, unsafe_allow_html=True)

    # ---------- SIDEBAR BRANDING ----------
    with st.sidebar:
        st.markdown(
            """
            <div style="padding-left: 6px; margin-top: 15px;">
                <span style="font-size: 22px; font-weight: 700; color: #3A8BFF;">
                    EnerVision
                </span><br>
                <span style="font-size: 15px; color: #B45BFF;">
                    Smart Energy. Smarter Insight.
                </span>
            </div>
            <hr style="margin-top: 15px; margin-bottom: 15px; border: 1px solid #1F2937;">
            """,
            unsafe_allow_html=True,
        )

        if LOGO_PATH.exists():
            st.image(str(LOGO_PATH), width=220)
        else:
            st.error(f"Logo not found at: {LOGO_PATH}")


def page_header(title: str, subtitle: str | None = None):
    """
    Page header with:
    - Title on the left
    - Small logo on the right
    """
    col1, col2 = st.columns([6, 1])

    with col1:
        st.title(title)
        if subtitle:
            st.caption(subtitle)

    with col2:
        if LOGO_PATH.exists():
            st.image(str(LOGO_PATH), width=100)
