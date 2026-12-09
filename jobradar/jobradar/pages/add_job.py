import streamlit as st
from datetime import date

st.set_page_config(
    page_title="JobRadar | Post New Job",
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
    max-width: 1000px;
    padding-top: 2rem;
}

.brand {
    text-align: center;
    font-size: 36px;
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
    margin-bottom: 25px;
}

.form-title {
    text-align: center;
    color: #d4af37;
    font-size: 26px;
    font-weight: bold;
    margin-top: 25px;
}

.description {
    text-align: center;
    color: #aaaaaa;
    margin-bottom: 30px;
}

.stTextInput label,
.stTextArea label,
.stNumberInput label,
.stDateInput label,
.stSelectbox label {
    color: #d4af37 !important;
    font-weight: 600;
}

.stTextInput input,
.stTextArea textarea,
.stNumberInput input {
    background: #202020;
    color: white;
    border: 1px solid #806526;
    border-radius: 7px;
}

.stSelectbox div[data-baseweb="select"] {
    background: #202020;
}

.stDateInput input {
    background: #202020;
    color: white;
    border: 1px solid #806526;
}

div.stFormSubmitButton > button,
div.stButton > button {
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
    background: #171717;
    color: #d4af37;
    border: 1px solid #806526;
}

div.stButton > button:hover {
    background: #d4af37;
    color: #080808;
}

.footer {
    text-align: center;
    color: #777777;
    margin-top: 40px;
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

<div class="form-title">
    POST A NEW JOB NOTIFICATION
</div>

<div class="description">
    Fill in all the details below to publish a new job opportunity for candidates.
</div>
""", unsafe_allow_html=True)


# ---------------- NAVIGATION ----------------

if st.button("← BACK TO ADMIN DASHBOARD"):
    st.switch_page("pages/admin_home.py")


st.divider()


# ---------------- JOB FORM ----------------

with st.form("add_job_form"):

    st.subheader("Job Information")

    col1, col2 = st.columns(2)

    with col1:

        job_title = st.text_input(
            "Job Title",
            placeholder="Enter job title"
        )

        company_name = st.text_input(
            "Company Name",
            placeholder="Enter company name"
        )

        job_role = st.text_input(
            "Job Role",
            placeholder="Enter job role"
        )

        employment_type = st.selectbox(
            "Employment Type",
            ["Full-Time", "Part-Time", "Internship"]
        )

        experience_required = st.text_input(
            "Experience Required",
            placeholder="Example: 0-2 years"
        )

        job_location = st.text_input(
            "Job Location",
            placeholder="Enter job location"
        )

    with col2:

        salary_package = st.text_input(
            "Salary / Package",
            placeholder="Example: 3-5 LPA"
        )

        number_of_openings = st.number_input(
            "Number of Openings",
            min_value=1,
            value=1,
            step=1
        )

        application_deadline = st.date_input(
            "Application Deadline",
            min_value=date.today()
        )

        job_status = st.selectbox(
            "Job Status",
            ["Active", "Closed"]
        )

        company_logo = st.text_input(
            "Company Logo URL (Optional)",
            placeholder="Enter direct image URL"
        )

    st.divider()

    st.subheader("Skills and Application Details")

    required_skills = st.text_area(
        "Required Skills",
        placeholder="Enter required skills",
        height=100
    )

    apply_link = st.text_input(
        "Apply Link",
        placeholder="https://company.com/careers"
    )

    job_description = st.text_area(
        "Job Description",
        placeholder="Enter complete job description",
        height=180
    )

    st.divider()

    submit_job = st.form_submit_button(
        "POST JOB NOTIFICATION",
        use_container_width=True
    )


# ---------------- FORM VALIDATION ----------------

if submit_job:

    if not all([
        job_title,
        company_name,
        job_role,
        experience_required,
        job_location,
        salary_package,
        required_skills,
        apply_link,
        job_description
    ]):
        st.error("Please fill in all the required fields.")

    elif not apply_link.startswith(("http://", "https://")):
        st.error("Please enter a valid application URL.")

    elif company_logo and not company_logo.startswith(("http://", "https://")):
        st.error("Please enter a valid company logo URL.")

    else:
        st.success("All job details have been entered successfully.")

        st.info(
            "Django Job Creation API connection is pending. "
            "The job has not yet been saved to the database."
        )


# ---------------- FOOTER ----------------

st.markdown("""
<div class="footer">
    Copyright © 2026 JobRadar. All Rights Reserved.
</div>
""", unsafe_allow_html=True)