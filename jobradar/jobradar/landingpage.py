import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="JobRadar | Find Your Next Opportunity",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS
st.markdown("""
<style>

/* Main Background */
.stApp {
    background: linear-gradient(135deg, #080808, #171717, #080808);
    color: white;
}

/* Hide Streamlit Elements */
#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

header {
    visibility: hidden;
}

/* Main Container */
.block-container {
    padding-top: 2rem;
    padding-bottom: 0rem;
    max-width: 1200px;
}

/* Brand */
.brand {
    font-size: 32px;
    font-weight: 900;
    letter-spacing: 3px;
    color: white;
    margin-bottom: 70px;
}

.brand span {
    color: #d4af37;
}

/* Hero Section */
.eyebrow {
    color: #d4af37;
    letter-spacing: 5px;
    font-size: 12px;
    font-weight: bold;
    margin-bottom: 20px;
}

.hero-title {
    font-size: 65px;
    font-weight: 800;
    line-height: 1.15;
    color: #ffffff;
    margin-bottom: 20px;
}

.hero-title span {
    color: #d4af37;
}

.hero-description {
    font-size: 18px;
    color: #b5b5b5;
    line-height: 1.8;
    max-width: 650px;
    margin-bottom: 35px;
}

/* Bottom Note */
.note {
    color: #888888;
    font-size: 13px;
    margin-top: 35px;
}

/* Buttons */
div.stButton > button {
    width: 100%;
    height: 52px;
    border-radius: 8px;
    font-size: 15px;
    font-weight: bold;
    transition: 0.3s ease;
}

div.stButton > button[kind="primary"] {
    background-color: #d4af37;
    color: #080808;
    border: 1px solid #d4af37;
}

div.stButton > button[kind="primary"]:hover {
    background-color: #f0ce62;
    border-color: #f0ce62;
}

div.stButton > button[kind="secondary"] {
    background-color: transparent;
    color: #d4af37;
    border: 1px solid #d4af37;
}

div.stButton > button[kind="secondary"]:hover {
    background-color: #d4af37;
    color: #080808;
}

/* Decorative Panel */
.hero-panel {
    background: linear-gradient(145deg, #202020, #101010);
    border: 1px solid #5c4b1d;
    border-radius: 20px;
    padding: 45px 30px;
    text-align: center;
    margin-top: 50px;
    box-shadow: 0 15px 50px rgba(0,0,0,0.5);
}

.panel-icon {
    font-size: 75px;
    margin-bottom: 20px;
}

.panel-title {
    color: #d4af37;
    font-size: 24px;
    font-weight: bold;
}

.panel-text {
    color: #aaaaaa;
    font-size: 15px;
    line-height: 1.7;
}

@media (max-width: 768px) {
    .hero-title {
        font-size: 40px;
    }

    .brand {
        margin-bottom: 40px;
    }
}

</style>
""", unsafe_allow_html=True)


# Brand
st.markdown("""
<div class="brand">
    JOB<span>RADAR</span>
</div>
""", unsafe_allow_html=True)


# Hero Layout
left, right = st.columns([1.5, 1], gap="large")


# Left Section
with left:

    st.markdown("""
    <p class="eyebrow">YOUR NEXT CHAPTER STARTS HERE</p>

    <div class="hero-title">
        Find work that<br>
        moves you <span>forward.</span>
    </div>

    <div class="hero-description">
        Explore opportunities, discover companies, and take
        the next step in your career with JobRadar.
        Your professional journey starts here.
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        if st.button("CREATE YOUR ACCOUNT", type="primary"):
            st.switch_page("pages/signup.py")

    with col2:
        if st.button("SIGN IN", type="secondary"):
            st.switch_page("pages/signin.py")

    st.markdown("""
    <p class="note">
        Your next opportunity could be one search away.
    </p>
    """, unsafe_allow_html=True)


# Right Section
# Right Section
with right:

    st.markdown("""
<div style="
    background: linear-gradient(145deg, #202020, #101010);
    border: 1px solid #806526;
    border-radius: 20px;
    padding: 55px 30px;
    text-align: center;
    margin-top: 50px;
    box-shadow: 0 15px 50px rgba(0,0,0,0.5);
">
    <div style="font-size: 75px; margin-bottom: 20px;">
        💼
    </div>
    <h2 style="color: #d4af37; font-size: 25px;">
        Discover Your Future
    </h2>
    <p style="color: #aaaaaa; font-size: 15px; line-height: 1.8;">
        Find career opportunities that match your skills and ambitions.
        <br><br>
        Connect with companies.<br>
        Explore new opportunities.<br>
        Build your future.
    </p>
</div>
""", unsafe_allow_html=True)