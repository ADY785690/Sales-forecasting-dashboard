import streamlit as st

st.title("🎯 AI Lead Scoring System")

company_size = st.selectbox(
    "Company Size",
    ["Small", "Medium", "Large"]
)

budget = st.number_input(
    "Budget (₹)",
    min_value=0,
    value=50000
)

meetings = st.number_input(
    "Meetings Attended",
    min_value=0,
    value=1
)

if st.button("Calculate Lead Score"):

    score = 0

    if company_size == "Large":
        score += 40
    elif company_size == "Medium":
        score += 25
    else:
        score += 10

    score += min(budget / 5000, 30)

    score += meetings * 10

    score = min(int(score), 100)

    st.metric("Lead Score", score)

    if score >= 80:
        st.success("🔥 Hot Lead")
    elif score >= 50:
        st.warning("🟡 Warm Lead")
    else:
        st.error("🔵 Cold Lead")
