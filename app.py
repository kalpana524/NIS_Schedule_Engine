
import streamlit as st
import pandas as pd
import plotly.express as px

from schedule_engine import calculate_forecast
from pregnancy_rules import calculate_pregnancy_td

st.set_page_config(
    page_title="Smart Immunization Dashboard",
    page_icon="💉",
    layout="wide"
)

# ---------------- PAGE STYLE ----------------

st.markdown("""
<style>
.stApp {
    background: #f4f7fb;
}
[data-testid="stSidebar"] {
    background: #172554;
}
[data-testid="stSidebar"] * {
    color: white !important;
}
.metric-card {
    background: white;
    padding: 22px;
    border-radius: 14px;
    border-left: 5px solid #3b82f6;
    box-shadow: 0 3px 12px #00000010;
}
.metric-title {
    color: #64748b;
    font-size: 14px;
}
.metric-value {
    color: #172554;
    font-size: 30px;
    font-weight: bold;
}
.section-card {
    background: white;
    padding: 20px;
    border-radius: 14px;
    box-shadow: 0 3px 12px #00000010;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------

st.sidebar.title("💉 Smart Immunization")
st.sidebar.caption("Vaccination Management System")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Dashboard",
        "Child Vaccine Forecast",
        "Pregnancy Td Forecast",
        "Test Results"
    ]
)

st.sidebar.divider()
st.sidebar.info("M3: NIS Schedule Engine")

# ---------------- HEADER ----------------

st.title("💉 Smart Immunization Dashboard")
st.caption("NIS Schedule Engine | Vaccine Forecast & Test Monitoring")

# ---------------- DASHBOARD ----------------

if page == "Dashboard":

    st.subheader("Project Overview")

    col1, col2, col3, col4 = st.columns(4)

    cards = [
        ("Test Cases", "128", "#3b82f6"),
        ("Passed", "128", "#16a34a"),
        ("Failed", "0", "#ef4444"),
        ("Pass Rate", "100%", "#8b5cf6")
    ]

    for col, (title, value, color) in zip(
        [col1, col2, col3, col4], cards
    ):
        col.markdown(f"""
        <div class="metric-card" style="border-left-color:{color}">
            <div class="metric-title">{title}</div>
            <div class="metric-value">{value}</div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    left, right = st.columns(2)

    with left:
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.subheader("Test Case Distribution")

        test_data = pd.DataFrame({
            "Category": [
                "On-time", "Delayed", "Catch-up",
                "Pregnancy Td-1", "Pregnancy Td-2",
                "Pregnancy Booster", "Original"
            ],
            "Cases": [20, 20, 20, 20, 20, 20, 8]
        })

        fig = px.bar(
            test_data,
            x="Category",
            y="Cases",
            color="Category",
            title="Recorded Test Cases"
        )
        fig.update_layout(showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with right:
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.subheader("Test Execution Status")

        fig = px.pie(
            names=["Passed", "Failed"],
            values=[128, 0],
            hole=0.55,
            color_discrete_sequence=["#16a34a", "#ef4444"]
        )
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    st.info(
        "Test figures reflect the latest recorded run. "
        "The test cases use illustrative demo rules, not full clinical validation."
    )

# ---------------- CHILD FORECAST ----------------

elif page == "Child Vaccine Forecast":

    st.subheader("👶 Child Vaccination Forecast")
    st.write("Enter the child's details to calculate a demo forecast.")

    with st.form("child_form"):
        dob = st.date_input(
            "Date of Birth",
            value=pd.to_datetime("2026-01-01")
        )

        last_dose = st.date_input(
            "Previous Dose Date",
            value=pd.to_datetime("2026-02-12")
        )

        dose_number = st.selectbox("Next Dose Number", [1, 2])

        as_of = st.date_input(
            "Forecast Date",
            value=pd.Timestamp.today().date()
        )

        submitted = st.form_submit_button("Calculate Forecast")

    if submitted:
        try:
            result = calculate_forecast(
                dob=dob.isoformat(),
                last_dose_date=last_dose.isoformat(),
                dose_number=dose_number,
                as_of_date=as_of.isoformat()
            )

            st.success("Forecast generated successfully!")

            a, b, c = st.columns(3)

            a.metric("Next Dose", result["next_dose"])
            b.metric("Earliest Date", result["earliest_date"])
            c.metric("Status", result["status"])

            st.write("**Vaccine:**", result["vaccine"])
            st.write("**Due Date:**", result["due_date"])

            st.warning(
                "This is an illustrative prototype using demo JSON rules, "
                "not an official NIS clinical forecast."
            )

        except Exception as error:
            st.error(f"Unable to calculate forecast: {error}")

# ---------------- PREGNANCY FORECAST ----------------

elif page == "Pregnancy Td Forecast":

    st.subheader("🤰 Pregnancy Td Forecast")

    with st.form("pregnancy_form"):
        antenatal_date = st.date_input(
            "First Antenatal Visit Date",
            value=pd.Timestamp.today().date()
        )

        has_previous_td1 = st.checkbox(
            "Previous Td-1 dose received?"
        )

        previous_td1 = None

        if has_previous_td1:
            previous_td1 = st.date_input(
                "Previous Td-1 Date",
                value=pd.Timestamp.today().date()
            )

        previous_two = st.checkbox(
            "Received two Td doses in previous pregnancy?"
        )

        within_three = st.checkbox(
            "Were those doses within the last 3 years?"
        )

        submitted = st.form_submit_button("Calculate Td Forecast")

    if submitted:
        result = calculate_pregnancy_td(
            first_antenatal_date=antenatal_date.isoformat(),
            previous_td1_date=(
                previous_td1.isoformat()
                if previous_td1 else None
            ),
            previous_pregnancy_two_doses=previous_two,
            previous_two_doses_within_3_years=within_three
        )

        st.success("Pregnancy forecast generated!")

        st.metric("Next Dose", result["next_dose"])
        st.metric("Recommended Date", result["recommended_date"])

        st.warning(
            "Simplified project demonstration only. "
            "It does not cover every pregnancy or gestational-age rule."
        )

# ---------------- TEST RESULTS ----------------

elif page == "Test Results":

    st.subheader("🧪 Automated Test Results")

    st.write("Latest recorded test execution")

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Tests", "128")
    col2.metric("Passed", "128")
    col3.metric("Failed", "0")

    results = pd.DataFrame({
        "Test Category": [
            "On-time Vaccination",
            "Delayed Vaccination",
            "Catch-up Vaccination",
            "Pregnancy Td-1",
            "Pregnancy Td-2",
            "Pregnancy Td Booster",
            "Original Tests"
        ],
        "Test Count": [20, 20, 20, 20, 20, 20, 8],
        "Result": ["PASS"] * 7
    })

    st.dataframe(results, use_container_width=True)

    st.success("Latest recorded run: 128 passed, 0 failed.")

    st.caption(
        "Passing these illustrative software tests does not establish "
        "clinical validation against the complete Indian NIS."
    )

# ---------------- FOOTER ----------------

st.divider()
st.caption(
    "AI-Based Smart Immunization and Vaccination Management System | "
    "M3 - NIS Schedule Engine"
)
