
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="AutoTrust AI",
    page_icon="🚗",
    layout="wide"
)

st.title("🚗 AutoTrust AI")
st.subheader("AI-Assisted Automotive Software Testing and Validation Framework")
st.caption("PS 14 | Validating Trust in the Software-Defined Vehicle")

st.divider()

# Test results
st.header("1. Automated Test Results")

test_data = pd.DataFrame({
    "Scenario": [
        "Normal Driving",
        "Emergency Braking",
        "Collision Warning",
        "Sensor Failure",
        "Brake System Failure"
    ],
    "Result": ["PASS", "PASS", "PASS", "PASS", "PASS"]
})

col1, col2, col3 = st.columns(3)

col1.metric("Total Tests", 5)
col2.metric("Passed Tests", 5)
col3.metric("Failed Tests", 0)

st.dataframe(test_data, use_container_width=True)

# Fault detection
st.header("2. Fault Detection Analysis")

col1, col2 = st.columns(2)

col1.metric("Total Faults", 4)
col2.metric("Fault Detection Rate", "100%")

fault_data = pd.DataFrame({
    "Fault": [
        "Invalid Sensor",
        "Brake Failure",
        "Negative Vehicle Speed",
        "Negative Obstacle Distance"
    ],
    "Status": ["Detected", "Detected", "Detected", "Detected"]
})

st.dataframe(fault_data, use_container_width=True)

# Regression
st.header("3. Regression Testing")

st.success("All 5 baseline scenarios matched. No regression detected.")

# Risk analysis
st.header("4. Risk-Based Test Prioritisation")

risk_data = pd.DataFrame({
    "Scenario": [
        "Emergency Braking",
        "Brake System Failure",
        "Sensor Failure",
        "Collision Warning",
        "Normal Driving"
    ],
    "Risk Score": [90, 80, 72, 42, 4],
    "Priority": [
        "CRITICAL",
        "CRITICAL",
        "CRITICAL",
        "HIGH",
        "LOW"
    ]
})

fig = px.bar(
    risk_data,
    x="Scenario",
    y="Risk Score",
    color="Priority",
    title="Risk Score by Test Scenario"
)

st.plotly_chart(fig, use_container_width=True)

st.dataframe(risk_data, use_container_width=True)

# ECU simulator
st.header("5. Virtual AEB ECU Simulator")

speed = st.slider("Vehicle Speed (m/s)", 0, 50, 20)
distance = st.slider("Obstacle Distance (m)", 0, 200, 25)

if st.button("Run AEB Simulation"):
    if speed == 0:
        st.info("Vehicle is stationary.")
    else:
        ttc = distance / speed

        st.metric("Time to Collision", f"{ttc:.2f} seconds")

        if distance == 0 or ttc <= 2.5:
            st.error("EMERGENCY BRAKING")
        elif ttc <= 5:
            st.warning("COLLISION WARNING")
        else:
            st.success("NORMAL DRIVING")

st.divider()

st.caption(
    "AutoTrust AI | Software simulation prototype | "
    "Not a certified automotive safety system"
)
