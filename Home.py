
import streamlit as st

# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Pune Real Estate Intelligence Platform",
    page_icon="🏙️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# 2. CUSTOM CSS
# =====================================================

st.markdown("""
<style>

/* Main page */
.main .block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1250px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #17232F 0%,
        #111820 100%
    );
    border-right: 1px solid #344451;
}

[data-testid="stSidebar"] > div:first-child {
    padding-top: 1.5rem;
}

/* Sidebar navigation */
[data-testid="stSidebarNav"] a {
    border-radius: 9px;
    margin: 5px 8px;
    transition: all 0.2s ease;
}

[data-testid="stSidebarNav"] a:hover {
    background-color: #24465B;
    color: white;
}

[data-testid="stSidebarNav"] a[aria-current="page"] {
    background-color: #24566B;
    color: white;
    font-weight: 700;
}

/* Sidebar divider */
[data-testid="stSidebar"] hr {
    border-color: #344451;
}

/* Hero section */
.hero {
    padding: 45px 40px;
    border-radius: 18px;
    background: linear-gradient(120deg, #123047, #24566B);
    color: white;
    margin-bottom: 30px;
}

.hero h1 {
    font-size: 38px;
    font-weight: 750;
    margin-bottom: 15px;
    color: white;
}

.hero p {
    font-size: 17px;
    color: #E0EAF0;
    line-height: 1.8;
}

/* Section headings */
.section-heading {
    font-size: 27px;
    font-weight: 700;
    margin-top: 35px;
    margin-bottom: 20px;
}

/* Feature cards */
.feature-card {
    padding: 24px;
    border: 1px solid rgba(128,128,128,0.3);
    border-radius: 14px;
    min-height: 220px;
    background: rgba(128,128,128,0.06);
    transition: 0.3s ease;
}

.feature-card:hover {
    border-color: #2696B8;
    transform: translateY(-4px);
}

.feature-card h3 {
    font-size: 20px;
    margin-bottom: 15px;
}

.feature-card p {
    font-size: 14px;
    line-height: 1.7;
    color: #AEB8C0;
}

/* Footer */
.footer {
    text-align: center;
    padding: 25px 10px;
    color: #999999;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 3. SIDEBAR BRANDING
# =====================================================

st.sidebar.title("🏙️ REAL ESTATE")

st.sidebar.caption("INTELLIGENCE PLATFORM")

st.sidebar.divider()

st.sidebar.markdown("### 🧭 Explore the Platform")

st.sidebar.write(
    "Select a module from the navigation menu to explore the application."
)

st.sidebar.divider()

st.sidebar.markdown("### 📋 Project Information")

st.sidebar.info(
    """
    **Pune Real Estate Capstone Project**

    Data Science & Machine Learning

    Property Price Prediction

    Real Estate Analytics

    Content-Based Recommendation
    """
)

st.sidebar.divider()

st.sidebar.caption("Built with Python and Streamlit")


# =====================================================
# 4. HERO / WELCOME SECTION
# =====================================================

st.markdown("""
<div class="hero">
<h1>🏙️ Pune Real Estate Intelligence Platform</h1>
<p>
Welcome to your Real Estate Capstone Project.
Explore property price prediction, analyze Pune's
real estate market, and discover similar properties
using content-based recommendation techniques.
</p>
</div>
""", unsafe_allow_html=True)


# =====================================================
# 5. PROJECT OVERVIEW
# =====================================================

st.markdown(
    '<div class="section-heading">📌 Project Overview</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="Property Records",
        value="4,778"
    )

with col2:
    st.metric(
        label="Application Modules",
        value="3"
    )

with col3:
    st.metric(
        label="Study Area",
        value="Pune"
    )


# =====================================================
# 6. PLATFORM FEATURES
# =====================================================

st.markdown(
    '<div class="section-heading">🚀 Explore Platform Features</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
<div class="feature-card">
<h3>💰 Price Predictor</h3>
<p>
Explore property price predictions using property
characteristics such as property type, bedrooms,
bathrooms, balconies and other available inputs.
</p>
</div>
""", unsafe_allow_html=True)

with col2:
    st.markdown("""
<div class="feature-card">
<h3>📊 Real Estate Analytics</h3>
<p>
Explore property data through interactive
visualizations, geographical analysis, feature
distributions and word clouds.
</p>
</div>
""", unsafe_allow_html=True)

with col3:
    st.markdown("""
<div class="feature-card">
<h3>🏘️ Property Recommendation</h3>
<p>
Discover similar properties using facilities,
property characteristics and nearby landmark
information through similarity-based techniques.
</p>
</div>
""", unsafe_allow_html=True)


# =====================================================
# 7. HOW TO USE THE APPLICATION
# =====================================================

st.markdown(
    '<div class="section-heading">🧭 How to Use the Application</div>',
    unsafe_allow_html=True
)

with st.container(border=True):

    st.markdown("### 01. 💰 Price Predictor")

    st.write(
        "Enter property details and explore the predicted property price."
    )

    st.divider()

    st.markdown("### 02. 📊 Real Estate Analytics")

    st.write(
        "Explore real estate data, interactive visualizations "
        "and market insights."
    )

    st.divider()

    st.markdown("### 03. 🏘️ Property Recommendation")

    st.write(
        "Select a property and discover similar properties "
        "using the recommendation engine."
    )


# =====================================================
# 8. PROJECT OBJECTIVE
# =====================================================

st.markdown(
    '<div class="section-heading">🎯 Project Objective</div>',
    unsafe_allow_html=True
)

with st.container(border=True):

    st.write(
        "The objective of this project is to explore Pune's "
        "real estate market using data science and machine "
        "learning techniques. The application combines "
        "property price prediction, exploratory data analysis "
        "and content-based property recommendations in "
        "one integrated platform."
    )


# =====================================================
# 9. FOOTER
# =====================================================

st.divider()

st.markdown("""
<div class="footer">
<p><b>🏙️ Pune Real Estate Intelligence Platform</b></p>
<p>Real Estate Capstone Project | Data Science & Machine Learning</p>
<p>Built with Python, Streamlit, Pandas and Scikit-learn</p>
</div>
""", unsafe_allow_html=True)
