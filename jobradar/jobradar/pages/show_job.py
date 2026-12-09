import streamlit as st
import requests

st.set_page_config(
    page_title="Manage Job Notifications | JobRadar",
    page_icon="💼",
    layout="wide"
)

DJANGO_URL = "http://127.0.0.1:8000"

# ---------------- CSS ----------------

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #080808, #171717);
    color: white;
}

h1, h2, h3, p, label {
    color: white !important;
}

.title {
    color: #d4af37;
    font-size: 32px;
    font-weight: bold;
    text-align: center;
}

.subtitle {
    color: #bbbbbb;
    text-align: center;
    margin-bottom: 25px;
}

.job-card {
    background: #171717;
    border: 1px solid #806526;
    border-radius: 12px;
    padding: 20px;
    margin: 12px 0;
}

.job-title {
    color: #d4af37;
    font-size: 21px;
    font-weight: bold;
}

.company {
    color: #cccccc;
    font-size: 16px;
}

.label {
    color: #d4af37;
    font-weight: bold;
}

div.stButton > button {
    background-color: #d4af37;
    color: black;
    border-radius: 7px;
    border: none;
    font-weight: bold;
    width: 100%;
}

div.stButton > button:hover {
    background-color: #f0cf65;
    color: black;
}
</style>
""", unsafe_allow_html=True)


# ---------------- PAGE HEADING ----------------

st.markdown(
    '<div class="title">MANAGE POSTED JOB NOTIFICATIONS</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Admin panel to view, update, delete, and inspect all posted job notifications</div>',
    unsafe_allow_html=True
)

st.divider()


# ---------------- NAVIGATION ----------------

nav1, nav2, nav3 = st.columns(3)

with nav1:
    if st.button("POST NEW JOB"):
        st.switch_page("pages/add_job.py")

with nav2:
    if st.button("ADMIN DASHBOARD"):
        st.switch_page("pages/admin_home.py")

with nav3:
    if st.button("LOG OUT"):
        st.session_state.clear()
        st.switch_page("landingpage.py")


st.divider()


# ---------------- FETCH JOBS ----------------

st.subheader("All Posted Job Notifications")

try:
    response = requests.get(
        f"{DJANGO_URL}/api/jobs/",
        timeout=10
    )

    if response.status_code == 200:

        data = response.json()

        if isinstance(data, dict):
            jobs = data.get("results", data.get("jobs", []))
        else:
            jobs = data

        if jobs:

            st.success(f"Total Jobs Posted: {len(jobs)}")

            # ---------------- DISPLAY JOBS ----------------

            for job in jobs:

                job_id = job.get("id")
                job_title = job.get("job_title", "Not Available")
                company_name = job.get("company_name", "Not Available")
                company_logo = job.get("company_logo", "")
                job_role = job.get("job_role", "Not Available")
                required_skills = job.get("required_skills", "Not Available")
                job_location = job.get("job_location", "Not Available")
                employment_type = job.get("employment_type", "Not Available")
                experience = job.get("experience_required", "Not Available")
                openings = job.get("number_of_openings", 0)
                salary = job.get("salary_package", "Not Available")
                deadline = job.get("application_deadline") or "Ongoing"
                status = job.get("job_status", "Not Available")

                st.markdown('<div class="job-card">', unsafe_allow_html=True)

                col1, col2 = st.columns([1, 4])

                with col1:
                    if company_logo:
                        st.image(company_logo, width=100)
                    else:
                        st.markdown("### 🏢")

                with col2:
                    st.markdown(
                        f'<div class="job-title">{job_title}</div>',
                        unsafe_allow_html=True
                    )
                    st.markdown(
                        f'<div class="company">{company_name}</div>',
                        unsafe_allow_html=True
                    )

                st.markdown("---")

                c1, c2, c3, c4 = st.columns(4)

                with c1:
                    st.markdown("**Role & Skills**")
                    st.write(job_role)
                    st.caption(f"Skills: {required_skills}")

                with c2:
                    st.markdown("**Location & Type**")
                    st.write(job_location)
                    st.caption(employment_type)

                with c3:
                    st.markdown("**Experience & Openings**")
                    st.write(experience)
                    st.caption(
                        f"{openings} opening{'s' if openings != 1 else ''}"
                    )

                with c4:
                    st.markdown("**Salary Package**")
                    st.write(salary)

                c5, c6 = st.columns(2)

                with c5:
                    st.markdown("**Application Deadline**")
                    st.write(deadline)

                with c6:
                    st.markdown("**Job Status**")
                    if status == "Active":
                        st.success(status)
                    else:
                        st.error(status)

                st.markdown("---")

                # ---------------- OPERATIONS ----------------

                op1, op2, op3 = st.columns(3)

                with op1:
                    if st.button(
                        "UPDATE JOB",
                        key=f"update_{job_id}"
                    ):
                        st.session_state["selected_job_id"] = job_id
                        st.switch_page("pages/update_job.py")

                with op2:
                    if st.button(
                        "DELETE JOB",
                        key=f"delete_{job_id}"
                    ):
                        st.session_state["selected_job_id"] = job_id
                        st.switch_page("pages/delete_job.py")

                with op3:
                    if st.button(
                        "VIEW / MANAGE",
                        key=f"view_{job_id}"
                    ):
                        st.session_state["selected_job_id"] = job_id
                        st.switch_page("pages/view_manage.py")


                st.markdown("</div>", unsafe_allow_html=True)
                st.divider()

        else:
            st.info("No job notifications posted yet.")

            if st.button("POST THE FIRST JOB"):
                st.switch_page("pages/add_job.py")

    else:
        st.error(
            f"Unable to retrieve jobs. "
            f"Server returned status code {response.status_code}."
        )

except requests.RequestException:
    st.error(
        "Cannot connect to Django backend. "
        "Please start your Django server and check the API connection."
    )