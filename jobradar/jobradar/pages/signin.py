import streamlit as st
import requests

st.set_page_config(
    page_title="JobRadar | Sign In",
    page_icon="🔐",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Django Backend URL
DJANGO_URL = "http://127.0.0.1:8000"

# Custom CSS
st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #080808, #171717, #080808);
    color: white;
}

#MainMenu, footer, header {
    visibility: hidden;
}

.block-container {
    max-width: 550px;
    padding-top: 5rem;
}

.signin-title {
    text-align: center;
    color: #d4af37;
    font-size: 32px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 10px;
}

.signin-subtitle {
    text-align: center;
    color: #aaaaaa;
    font-size: 14px;
    margin-bottom: 35px;
}

.signin-card {
    background: #171717;
    padding: 35px;
    border: 1px solid #806526;
    border-radius: 15px;
    box-shadow: 0 10px 40px rgba(0,0,0,0.5);
}

.stTextInput label {
    color: #d4af37 !important;
    font-weight: 600;
}

.stTextInput input {
    background-color: #242424;
    color: white;
    border: 1px solid #806526;
    border-radius: 7px;
}

div.stButton > button {
    width: 100%;
    height: 48px;
    border-radius: 7px;
    font-weight: bold;
}

div.stButton > button[kind="primary"] {
    background: #d4af37;
    color: #080808;
    border: none;
}

div.stButton > button[kind="primary"]:hover {
    background: #f0ce62;
}

.footer-text {
    text-align: center;
    color: #aaaaaa;
    margin-top: 25px;
}

</style>
""", unsafe_allow_html=True)


# Back to Home
if st.button("← Back to Home"):
    st.switch_page("landingpage.py")


# Sign In Card
st.markdown("""
<div class="signin-title">JOBRADAR SIGN IN</div>

<div class="signin-subtitle">
Welcome back! Sign in to continue your journey.
</div>
""", unsafe_allow_html=True)


with st.form("signin_form"):

    username = st.text_input(
        "Username",
        placeholder="Enter your username"
    )

    password = st.text_input(
        "Password",
        placeholder="Enter your password",
        type="password"
    )

    signin = st.form_submit_button(
        "SIGN IN",
        type="primary",
        use_container_width=True
    )

    if signin:

        if not username or not password:
            st.error("Please enter username and password.")

        else:
            st.info(
                "Django authentication API connection will be added next."
            )


if st.button("CANCEL"):
    st.switch_page("landingpage.py")


st.markdown("""
<div class="footer-text">
New user? Create an account to get started.
</div>
""", unsafe_allow_html=True)


if st.button("SIGN UP"):
    st.switch_page("pages/signup.py")