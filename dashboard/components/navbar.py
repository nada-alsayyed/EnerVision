import streamlit as st

def navbar():
    st.markdown("""
    <style>
    /* NAVBAR CONTAINER */
    .enervision-navbar {
        background-color: #0B1528;
        padding: 12px 20px;
        border-bottom: 1px solid #1F2A44;
        display: flex;
        justify-content: space-between;
        align-items: center;
        box-shadow: 0 0 15px rgba(0,0,0,0.4);
    }

    /* NAVBAR LOGO */
    .enervision-navbar-logo {
        font-size: 22px;
        font-weight: 700;
        color: #3A8BFF;
        letter-spacing: 0.5px;
        text-transform: uppercase;
    }

    /* NAVBAR LINKS */
    .enervision-navbar-links a {
        color: #E5E7EB;
        margin-right: 18px;
        font-size: 16px;
        text-decoration: none;
        transition: 0.2s;
        padding: 6px 10px;
        border-radius: 6px;
    }
    .enervision-navbar-links a:hover {
        background-color: rgba(58, 139, 255, 0.15);
        color: #6BCBFF;
    }

    /* ACTIVE LINK */
    .enervision-active {
        background-color: rgba(58, 139, 255, 0.28) !important;
        border-left: 3px solid #3A8BFF;
        padding-left: 7px !important;
        color: #3A8BFF !important;
        font-weight: 700 !important;
    }
    </style>
    """, unsafe_allow_html=True)

    # Get current page
    query_params = st.experimental_get_query_params()
    page = query_params.get("page", ["Home"])[0]

    # Navigation buttons
    pages = {
        "Home": "Home",
        "Overview": "1_Overview",
        "Analysis": "2_Analysis",
        "Model": "3_Model",
        "Predictions": "4_Predictions",
        "Recommendation": "5_Recommendation"
    }

    # Build navbar HTML
    links_html = ""
    for name, target in pages.items():
        active_class = "enervision-active" if page == name else ""
        links_html += f"""
        <a class="{active_class}" href="/?page={name}">{name}</a>
        """

    # Render navbar
    st.markdown(f"""
    <div class="enervision-navbar">
        <div class="enervision-navbar-logo">EnerVision</div>
        <div class="enervision-navbar-links">
            {links_html}
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Switch pages
    if page != "Home":
        st.experimental_set_query_params(page=page)
