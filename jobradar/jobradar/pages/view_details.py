import streamlit as st
import requests

st.set_page_config(
page_title="JobRadar - Job Details",
page_icon="💼",
layout="wide"
)

DJANGO_URL = "[http://127.0.0.1:8000](http://127.0.0.1:8000)"

# ---------------- CSS ----------------

st.markdown("""

\<style> .stApp {     background: linear-gradient(135deg, #080808, #171717);     color: white; }  h1, h2, h3, p, label {     color: white !important; }  .title {     color: #d4af37;     text-align: center;     font-size: 36px;     font-weight: bold; }  .subtitle {     color: #d4af37;     text-align: center;     font-size: 23px; }  .job-card {     background: #171717;     border: 1px solid #806526;     border-radius: 12px;     padding: 25px;     margin-top: 20px; }  .job-title {     color: #d4af37;     font-size: 27px;     font-weight: bold; }  .company {     color: #cccccc;     font-size: 20px; }  .info-label {     color: #d4af37;     font-weight: bold; }  div.stButton > button {     background-color: #d4af37;     color: black;     border-radius: 7px;     border: none;     font-weight: bold;     width: 100%; }  div.stButton > button\:hover {     background-color: #f0cf65;     color: black; } \</style>

""", unsafe_allow_html=True)

# ---------------- GET SELECTED JOB ID ----------------

job_id = st.session_state.get("selected_job_id")

if not job_id:
    st.warning("Please select a job to view its details.")

if st.button("BACK TO JOBS"):
    st.switch_page("pages/jobseeker_home.py")

st.stop()


# ---------------- PAGE HEADING ----------------

st.markdown(
'\<div class="title">JOBRADAR\</div>',
unsafe_allow_html=True
)

st.markdown(
'\<div class="subtitle">COMPLETE JOB INFORMATION\</div>',
unsafe_allow_html=True
)

st.divider()

# ---------------- FETCH JOB DETAILS ----------------

try:
    response = requests.get(
        f"{DJANGO_URL}/api/jobs/{job_id}/",
        timeout=10
    )

    if response.status_code == 200:
        job = response.json()

        # Continue your job details code here

    else:
        st.error(
            f"Unable to retrieve job details. "
            f"Status code: {response.status_code}"
        )

except requests.RequestException as e:
    st.error(f"Cannot connect to Django backend: {e}")

    # ---------------- COMPANY INFORMATION ----------------

    col1, col2 = st.columns([1, 5])

    with col1:

        if company_logo:
            st.image(company_logo, width=110)
        else:
            st.markdown("## 🏢")

    with col2:

        st.markdown(
            f'<div class="job-title">{job_title}</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            f'<div class="company">{company_name}</div>',
            unsafe_allow_html=True
        )

    st.divider()

    # ---------------- JOB INFORMATION ----------------

    st.subheader("Job Information")

    details = [
        ("Job ID", job.get("id", "Not Available")),
        ("Job Title", job_title),
        ("Company Name", company_name),
        ("Job Role", job.get("job_role", "Not Available")),
        ("Employment Type", job.get("employment_type", "Not Available")),
        ("Experience Required", job.get("experience_required", "Not Available")),
        ("Job Location", job.get("job_location", "Not Available")),
        ("Salary Package", job.get("salary_package", "Not Available")),
        ("Number of Openings", job.get("number_of_openings", "Not Available")),
        ("Application Deadline", job.get("application_deadline") or "Ongoing"),
        ("Required Skills", job.get("required_skills", "Not Available")),
        ("Job Status", job.get("job_status", "Not Available")),
        ("Posted Date", job.get("posted_date", "Not Available")),
    ]

    for label, value in details:

        c1, c2 = st.columns([2, 5])

        with c1:
            st.markdown(
                f'<p class="info-label">{label}</p>',
                unsafe_allow_html=True
            )

        with c2:
            st.write(value)

    st.divider()

    # ---------------- JOB DESCRIPTION ----------------

    st.subheader("Job Description")

    st.write(
        job.get(
            "job_description",
            "No job description available."
        )
    )

    st.divider()

    # ---------------- APPLY BUTTON ----------------

    st.subheader("Apply for this Job")

    apply_link = job.get("apply_link", "")

    if apply_link:

        st.link_button(
            "APPLY NOW",
            apply_link,
            use_container_width=True
        )

    else:
        st.info("Application link is not available.")

    st.divider()

    # ---------------- BACK BUTTON ----------------

    if st.button("BACK TO JOB SEEKER DASHBOARD"):
            st.switch_page("pages/jobseeker_home.py")

    else:
        st.error(
            f"Unable to retrieve job details. "
            f"Status code: {response.status_code}"
        )

except requests.exceptions.RequestException as e:
    st.error(f"Cannot connect to Django backend: {e}")
