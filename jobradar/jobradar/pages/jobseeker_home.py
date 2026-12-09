import streamlit as st
import requests

st.set_page_config(
    page_title="JobRadar | Job Seeker Dashboard",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="collapsed"
)

DJANGO_URL = "http://127.0.0.1:8000"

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
    max-width: 1450px;
    padding-top: 2rem;
}

.welcome-title {
    color: white;
    font-size: 28px;
    font-weight: bold;
}

.welcome-title span {
    color: #d4af37;
}

.welcome-description {
    color: #aaaaaa;
    font-size: 14px;
}

.section-title {
    color: #d4af37;
    font-size: 23px;
    font-weight: bold;
    margin-top: 25px;
    margin-bottom: 15px;
}

.job-card {
    background: #171717;
    border: 1px solid #806526;
    border-radius: 12px;
    padding: 22px;
    margin-bottom: 15px;
}

.job-title {
    color: #d4af37;
    font-size: 21px;
    font-weight: bold;
}

.company-name {
    color: white;
    font-size: 16px;
}

.job-info {
    color: #bbbbbb;
    font-size: 14px;
    line-height: 2;
}

.job-badge {
    display: inline-block;
    color: #d4af37;
    border: 1px solid #806526;
    border-radius: 5px;
    padding: 4px 10px;
    font-size: 12px;
}

div.stButton > button {
    width: 100%;
    height: 43px;
    background: #171717;
    color: #d4af37;
    border: 1px solid #806526;
    border-radius: 7px;
    font-weight: bold;
}

div.stButton > button:hover {
    background: #d4af37;
    color: black;
}

.stTextInput label,
.stSelectbox label {
    color: #d4af37 !important;
}

.footer {
    text-align: center;
    color: #777777;
    margin-top: 40px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- USER INFORMATION ----------------

username = st.session_state.get("username", "Job Seeker")


# ---------------- TOP HEADER ----------------

header1, header2 = st.columns([2, 2])

with header1:
    st.markdown(f"""
    <div class="welcome-title">
        Welcome, <span>{username}!</span>
    </div>
    <div class="welcome-description">
        Explore live job alerts and track your career opportunities.
    </div>
    """, unsafe_allow_html=True)

with header2:
    b1, b2, b3 = st.columns(3)

    with b1:
        if st.button("SAVED JOBS"):
            st.switch_page("pages/saved_jobs.py")

    with b2:
        if st.button("MY APPLICATIONS"):
            st.switch_page("pages/my_applications.py")

    with b3:
        if st.button("LOG OUT"):
            st.session_state.clear()
            st.switch_page("landingpage.py")


st.divider()


# ---------------- SEARCH AND FILTER ----------------

st.markdown(
    '<div class="section-title">Search & Filter Job Notifications</div>',
    unsafe_allow_html=True
)

with st.form("job_search_form"):

    col1, col2 = st.columns(2)

    with col1:
        keyword = st.text_input(
            "Search Title / Company",
            placeholder="e.g. Python, Infosys, Frontend..."
        )

        location = st.text_input(
            "Location",
            placeholder="e.g. Bangalore, Remote, Pune..."
        )

    with col2:
        skills = st.text_input(
            "Required Skills",
            placeholder="e.g. Django, SQL, React..."
        )

        experience = st.text_input(
            "Experience",
            placeholder="e.g. 0-2 years, 3+ years..."
        )

    employment_type = st.selectbox(
        "Employment Type",
        [
            "All Employment Types",
            "Full-Time",
            "Part-Time",
            "Internship"
        ]
    )

    search = st.form_submit_button(
        "SEARCH JOBS",
        use_container_width=True
    )


# ---------------- FETCH JOBS ----------------

params = {}

if search:
    if keyword:
        params["keyword"] = keyword

    if location:
        params["location"] = location

    if skills:
        params["skills"] = skills

    if experience:
        params["experience"] = experience

    if employment_type != "All Employment Types":
        params["employment_type"] = employment_type

if "jobs" not in st.session_state or search:
    try:
        response = requests.get(
            f"{DJANGO_URL}/api/jobs/",
            params=params,
            timeout=5
        )

        response.raise_for_status()

        st.session_state.jobs = response.json()

    except requests.exceptions.RequestException:
        st.session_state.jobs = None


# ---------------- LATEST JOB NOTIFICATIONS ----------------

st.divider()

if st.session_state.jobs is None:

    st.warning(
        "Unable to connect to the Django Jobs API. "
        "The backend API needs to be configured."
    )

else:

    jobs = st.session_state.jobs

    if isinstance(jobs, dict):
        jobs = jobs.get("results", jobs.get("jobs", []))

    st.markdown(
        f'<div class="section-title">Latest Job Notifications ({len(jobs)})</div>',
        unsafe_allow_html=True
    )

    if not jobs:

        st.info("No job notifications found.")

    else:

        for job in jobs:

            job_id = job.get("id")

            st.markdown('<div class="job-card">', unsafe_allow_html=True)

            col1, col2 = st.columns([1, 4])

            with col1:

                logo = job.get("company_logo")

                if logo:
                    st.image(logo, width=100)
                else:
                    st.markdown("### 🏢")

            with col2:

                st.markdown(
                    f'<div class="job-title">{job.get("job_title", "")}</div>',
                    unsafe_allow_html=True
                )

                st.markdown(
                    f'<div class="company-name">{job.get("company_name", "")}</div>',
                    unsafe_allow_html=True
                )

                st.markdown(
                    f"""
                    <div class="job-info">
                    <b>Role:</b> {job.get("job_role", "")}<br>
                    <b>Skills:</b> {job.get("required_skills", "")}<br>
                    <b>Location:</b> {job.get("job_location", "")}<br>
                    <b>Employment:</b> {job.get("employment_type", "")}<br>
                    <b>Experience:</b> {job.get("experience_required", "")}<br>
                    <b>Salary:</b> {job.get("salary_package", "")}<br>
                    <b>Deadline:</b> {job.get("application_deadline") or "Ongoing"}<br>
                    <span class="job-badge">{job.get("job_status", "")}</span>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                a, b, c = st.columns(3)

                with a:
                    if st.button("VIEW DETAILS", key=f"view_{job_id}"):
                        st.session_state.selected_job_id = job_id
                        st.switch_page("pages/view_details.py")

                with b:
                    if st.button("SAVE JOB", key=f"save_{job_id}"):
                        st.warning("Save Job API connection is pending.")

                with c:
                    if st.button(
                        "APPLY NOW",
                        key=f"apply_{job_id}",
                        disabled=not bool(job.get("apply_link"))
                    ):
                        st.warning("Application API connection is pending.")

            st.markdown('</div>', unsafe_allow_html=True)


# ---------------- FOOTER ----------------

st.markdown("""
<div class="footer">
    Copyright © 2026 JobRadar. All Rights Reserved.
</div>
""", unsafe_allow_html=True)