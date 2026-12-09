import streamlit as st
import requests

st.set_page_config(
    page_title="JobRadar - Delete Job",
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

.job-card {
    background: #171717;
    border: 1px solid #806526;
    border-radius: 12px;
    padding: 20px;
}

div.stButton > button {
    background-color: #d4af37;
    color: black;
    border-radius: 7px;
    font-weight: bold;
    border: none;
    width: 100%;
}

div.stButton > button:hover {
    background-color: #f0cf65;
    color: black;
}

.delete-button div.stButton > button {
    background-color: #b22222;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown(
    '<div class="brand">JOBRADAR</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Administration | Hiring Dashboard</div>',
    unsafe_allow_html=True
)

st.divider()

st.markdown(
    "<h2 style='text-align:center;color:#d4af37;'>DELETE JOB NOTIFICATION</h2>",
    unsafe_allow_html=True
)

st.warning(
    "Are you sure you want to delete this job notification? "
    "This action cannot be undone."
)


# ---------------- SELECTED JOB ----------------

job_id = st.session_state.get("selected_job_id")

if not job_id:
    st.error("No job selected. Please select a job from Manage Job Notifications.")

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
        st.error("Unable to retrieve job details.")
        st.stop()

    job = response.json()

except requests.RequestException:
    st.error("Cannot connect to Django backend. Please start the Django server.")
    st.stop()


# ---------------- JOB DETAILS ----------------

st.markdown('<div class="job-card">', unsafe_allow_html=True)

st.markdown("### Job Details")

st.markdown(f"**Job Title:** {job.get('job_title', 'N/A')}")

st.markdown(f"**Company Name:** {job.get('company_name', 'N/A')}")

st.markdown(f"**Job Role:** {job.get('job_role', 'N/A')}")

st.markdown(f"**Location:** {job.get('job_location', 'N/A')}")

st.markdown(f"**Employment Type:** {job.get('employment_type', 'N/A')}")

st.markdown(f"**Salary:** {job.get('salary_package', 'N/A')}")

st.markdown(f"**Job Status:** {job.get('job_status', 'N/A')}")

st.markdown('</div>', unsafe_allow_html=True)

st.divider()


# ---------------- DELETE CONFIRMATION ----------------

st.subheader("Confirm Your Action")

confirm = st.checkbox(
    "I understand that this job notification will be permanently deleted."
)

if st.button("CONFIRM DELETE"):

    if not confirm:
        st.warning("Please confirm before deleting the job.")

    else:
        try:
            delete_response = requests.delete(
                f"{DJANGO_URL}/api/jobs/{job_id}/",
                timeout=10
            )

            if delete_response.status_code in [200, 202, 204]:

                st.success("Job notification deleted successfully!")

                st.session_state.pop("selected_job_id", None)

                st.session_state.pop("confirm_delete_id", None)

                if st.button("BACK TO MANAGE JOBS"):
                    st.switch_page("pages/show_job.py")

            else:
                st.error(
                    f"Unable to delete job. "
                    f"Server returned status {delete_response.status_code}."
                )

        except requests.RequestException as e:
            st.error(f"Connection error: {e}")


# ---------------- CANCEL ----------------

if st.button("CANCEL / BACK TO MANAGE JOBS"):
    st.switch_page("pages/show_job.py")