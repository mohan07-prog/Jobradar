import streamlit as st

st.set_page_config(
    page_title="JobRadar | Admin Dashboard",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.stApp {
    background: #080808;
    color: white;
}

#MainMenu, footer, header {
    visibility: hidden;
}

.block-container {
    padding-top: 2rem;
    max-width: 1200px;
}

.brand {
    text-align: center;
    font-size: 38px;
    font-weight: 900;
    letter-spacing: 4px;
    color: white;
}

.brand span {
    color: #d4af37;
}

.subtitle {
    text-align: center;
    color: #aaaaaa;
    font-size: 16px;
}

.welcome {
    text-align: center;
    color: #d4af37;
    font-size: 27px;
    font-weight: bold;
    margin-top: 35px;
}

.description {
    text-align: center;
    color: #aaaaaa;
    margin-bottom: 30px;
}

.section-title {
    color: #d4af37;
    font-size: 23px;
    font-weight: bold;
    margin-top: 35px;
    margin-bottom: 20px;
}

.metric-card {
    background: #171717;
    border: 1px solid #806526;
    padding: 22px;
    border-radius: 12px;
    text-align: center;
}

.metric-label {
    color: #aaaaaa;
    font-size: 13px;
    font-weight: bold;
}

.metric-value {
    color: #d4af37;
    font-size: 32px;
    font-weight: bold;
    margin-top: 10px;
}

div.stButton > button {
    width: 100%;
    height: 48px;
    background: #171717;
    color: #d4af37;
    border: 1px solid #806526;
    border-radius: 8px;
    font-weight: bold;
}

div.stButton > button:hover {
    background: #d4af37;
    color: #080808;
}

.footer {
    text-align: center;
    color: #777777;
    font-size: 13px;
    margin-top: 45px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown("""
<div class="brand">
    JOB<span>RADAR</span>
</div>

<div class="subtitle">
    Administration | Hiring Dashboard
</div>

<div class="welcome">
    Welcome Admin!
</div>

<div class="description">
    Manage your hiring activities and job notifications here.
</div>
""", unsafe_allow_html=True)


st.divider()


# ---------------- DASHBOARD OVERVIEW ----------------

st.markdown(
    '<div class="section-title">Dashboard Overview</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-label">TOTAL JOBS POSTED</div>
        <div class="metric-value">—</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-label">ACTIVE JOB OPENINGS</div>
        <div class="metric-value">—</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-label">APPLICATIONS RECEIVED</div>
        <div class="metric-value">—</div>
    </div>
    """, unsafe_allow_html=True)


st.divider()


# ---------------- MANAGE HIRING DRIVE ----------------

st.markdown(
    '<div class="section-title">Manage Hiring Drive</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    if st.button("➕ POST A NEW JOB"):
        st.switch_page("pages/add_job.py")

    if st.button("📋 VIEW ALL JOBS"):
        st.switch_page("pages/show_job.py")

    if st.button("🔔 MANAGE NOTIFICATIONS"):
        st.switch_page("pages/manage_notifications.py")


with col2:
    if st.button("📨 VIEW APPLICATIONS"):
        st.switch_page("pages/view_applications.py")

    if st.button("👥 VIEW CANDIDATES"):
        st.switch_page("pages/view_candidates.py")


st.divider()


# ---------------- ADMINISTRATION ----------------

st.markdown(
    '<div class="section-title">Administration</div>',
    unsafe_allow_html=True
)

st.write(
    "Manage job postings, hiring drives and candidate applications."
)

if st.button("LOGOUT", type="primary"):
    st.session_state.clear()
    st.switch_page("landingpage.py")


# ---------------- FOOTER ----------------

st.markdown("""
<div class="footer">
    Copyright © 2026 JobRadar. All Rights Reserved.
</div>
""", unsafe_allow_html=True)