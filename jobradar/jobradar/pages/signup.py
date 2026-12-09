import streamlit as st

st.set_page_config(
    page_title="JobRadar | Create Account",
    page_icon="📝",
    layout="centered",
    initial_sidebar_state="collapsed"
)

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
    max-width: 600px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.signup-title {
    text-align: center;
    color: #d4af37;
    font-size: 32px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 8px;
}

.signup-subtitle {
    text-align: center;
    color: #aaaaaa;
    font-size: 14px;
    margin-bottom: 30px;
}

.stTextInput label,
.stTextArea label {
    color: #d4af37 !important;
    font-weight: 600;
}

.stTextInput input,
.stTextArea textarea {
    background-color: #242424;
    color: white;
    border: 1px solid #806526;
    border-radius: 7px;
}

div.stButton > button,
div.stFormSubmitButton > button {
    width: 100%;
    height: 48px;
    border-radius: 7px;
    font-weight: bold;
}

div.stFormSubmitButton > button {
    background: #d4af37;
    color: #080808;
    border: none;
}

div.stFormSubmitButton > button:hover {
    background: #f0ce62;
    color: #080808;
}

div.stButton > button {
    background: transparent;
    color: #d4af37;
    border: 1px solid #806526;
}

div.stButton > button:hover {
    background: #d4af37;
    color: #080808;
}

.footer-text {
    text-align: center;
    color: #aaaaaa;
    margin-top: 20px;
}

</style>
""", unsafe_allow_html=True)


# Back to Home
if st.button("← Back to Home"):
    st.switch_page("landingpage.py")


# Heading
st.markdown("""
<div class="signup-title">CREATE ACCOUNT</div>

<div class="signup-subtitle">
Join JobRadar and discover your next career opportunity.
</div>
""", unsafe_allow_html=True)


# Registration Form
with st.form("signup_form"):

    username = st.text_input(
        "Username",
        placeholder="Enter username"
    )

    password = st.text_input(
        "Password",
        placeholder="Enter password",
        type="password"
    )

    email = st.text_input(
        "Email",
        placeholder="Enter email address"
    )

    mobile = st.text_input(
        "Mobile",
        placeholder="Enter mobile number"
    )

    address = st.text_area(
        "Address",
        placeholder="Enter your address",
        height=100
    )

    signup = st.form_submit_button(
        "CREATE ACCOUNT",
        use_container_width=True
    )


# Form Validation
if signup:

    if not all([username, password, email, mobile, address]):
        st.error("Please fill in all the fields.")

    elif not mobile.isdigit() or len(mobile) != 10:
        st.error("Please enter a valid 10-digit mobile number.")

    elif "@" not in email or "." not in email:
        st.error("Please enter a valid email address.")

    else:
        st.success("Registration form completed successfully!")
        st.info("Django registration API connection will be added next.")


# Sign In Navigation
st.markdown("""
<div class="footer-text">
Already have an account? Sign in to continue.
</div>
""", unsafe_allow_html=True)


if st.button("SIGN IN"):
    st.switch_page("pages/signin.py")