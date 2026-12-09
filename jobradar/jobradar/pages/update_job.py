import streamlit as st
import requests
from datetime import date

st.set_page_config(
    page_title="JobRadar - Update Job",
    page_icon="💼",
    layout="centered"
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

.brand {
    color: #d4af37;
    text-align: center;
    font-size: 36px;
    font-weight: bold;
}

.subtitle {
    text-align: center;
    color: #bbbbbb;
}

div.stButton > button,
div.stFormSubmitButton > button {
    background-color: #d4af37;
    color: black;
    border-radius: 7px;
    font-weight: bold;
    border: none;
    width: 100%;
}

div.stButton > button:hover,
div.stFormSubmitButton > button:hover {
    background-color: #f0cf65;
    color: black;
}

hr {
    border-color: #806526;
}
</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown('<div class="brand">JOBRADAR</div>', unsafe_allow_html=True)

st.markdown(
    '<div class="subtitle">Administration | Hiring Dashboard</div>',
    unsafe_allow_html=True
)

st.divider()

st.markdown(
    "<h2 style='text-align:center;color:#d4af37;'>UPDATE JOB NOTIFICATION</h2>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center;'>Update the job details below to modify the existing job opportunity.</p>",
    unsafe_allow_html=True
)

st.divider()


# ---------------- GET SELECTED JOB ----------------

job_id = st.session_state.get("selected_job_id")

if not job_id:
    st.warning("No job selected. Please select a job from Manage Job Notifications.")

    if st.button("BACK TO MANAGE JOBS"):
        st.switch_page("pages/show_job.py")

    st.stop()


# ---------------- FETCH JOB DETAILS ----------------

try:
    response = requests.get(
        f"{DJANGO_URL}/api/jobs/{job_id}/",
        timeout=10
    )

    if response.status_code != 200:
        st.error("Unable to load job details from Django.")
        st.stop()

    job = response.json()

except requests.RequestException:
    st.error("Cannot connect to Django backend. Please start the Django server.")
    st.stop()


# ---------------- FORM ----------------

with st.form("update_job_form"):

    st.subheader("Job Information")

    job_title = st.text_input(
        "Job Title",
        value=job.get("job_title", "")
    )

    company_name = st.text_input(
        "Company Name",
        value=job.get("company_name", "")
    )

    job_role = st.text_input(
        "Job Role",
        value=job.get("job_role", "")
    )

    employment_options = ["Full-Time", "Part-Time", "Internship"]

    employment_value = job.get("employment_type", "Full-Time")

    employment_type = st.selectbox(
        "Employment Type",
        employment_options,
        index=employment_options.index(employment_value)
        if employment_value in employment_options else 0
    )

    experience_required = st.text_input(
        "Experience Required",
        value=job.get("experience_required", "")
    )

    job_location = st.text_input(
        "Job Location",
        value=job.get("job_location", "")
    )

    salary_package = st.text_input(
        "Salary / Package",
        value=job.get("salary_package", "")
    )

    number_of_openings = st.number_input(
        "Number of Openings",
        min_value=1,
        step=1,
        value=max(1, int(job.get("number_of_openings") or 1))
    )

    deadline_value = job.get("application_deadline")

    try:
        deadline_value = date.fromisoformat(deadline_value) if deadline_value else date.today()
    except (ValueError, TypeError):
        deadline_value = date.today()

    application_deadline = st.date_input(
        "Application Deadline",
        value=deadline_value
    )

    status_options = ["Active", "Closed"]

    status_value = job.get("job_status", "Active")

    job_status = st.selectbox(
        "Job Status",
        status_options,
        index=status_options.index(status_value)
        if status_value in status_options else 0
    )

    required_skills = st.text_area(
        "Required Skills",
        value=job.get("required_skills", ""),
        height=100
    )

    apply_link = st.text_input(
        "Apply Link",
        value=job.get("apply_link", "")
    )

    company_logo = st.text_input(
        "Company Logo / Banner URL",
        value=job.get("company_logo", "")
    )

    job_description = st.text_area(
        "Job Description",
        value=job.get("job_description", ""),
        height=180
    )

    st.divider()

    save_col, reset_col = st.columns(2)

    with save_col:
        save_button = st.form_submit_button("SAVE CHANGES")

    with reset_col:
        reset_button = st.form_submit_button("RESET")


# ---------------- SAVE CHANGES ----------------

if save_button:

    if not all([
        job_title.strip(),
        company_name.strip(),
        job_role.strip(),
        experience_required.strip(),
        job_location.strip(),
        salary_package.strip(),
        required_skills.strip(),
        apply_link.strip(),
        job_description.strip()
    ]):
        st.error("Please fill in all required fields.")

    elif not apply_link.startswith(("http://", "https://")):
        st.error("Please enter a valid Apply Link starting with http:// or https://.")

    elif company_logo and not company_logo.startswith(("http://", "https://")):
        st.error("Please enter a valid Company Logo URL.")

    else:

        updated_data = {
            "job_title": job_title,
            "company_name": company_name,
            "job_role": job_role,
            "employment_type": employment_type,
            "experience_required": experience_required,
            "job_location": job_location,
            "salary_package": salary_package,
            "number_of_openings": int(number_of_openings),
            "application_deadline": application_deadline.isoformat(),
            "job_status": job_status,
            "required_skills": required_skills,
            "apply_link": apply_link,
            "company_logo": company_logo,
            "job_description": job_description
        }

        try:
            update_response = requests.put(
                f"{DJANGO_URL}/api/jobs/{job_id}/",
                json=updated_data,
                timeout=10
            )

            if update_response.status_code in [200, 202, 204]:
                st.success("Job notification updated successfully!")

                st.session_state.pop("selected_job_id", None)

                if st.button("BACK TO MANAGE JOBS"):
                    st.switch_page("pages/show_job.py")

            else:
                st.error(
                    f"Unable to update job. "
                    f"Server returned status {update_response.status_code}."
                )
                st.code(update_response.text)

        except requests.RequestException as e:
            st.error(f"Connection error: {e}")


# ---------------- RESET MESSAGE ----------------

if reset_button:
    st.info("To reload the original job details, refresh this page.")


# ---------------- BACK BUTTON ----------------

if st.button("BACK TO MANAGE JOBS"):
    st.switch_page("pages/show_job.py")