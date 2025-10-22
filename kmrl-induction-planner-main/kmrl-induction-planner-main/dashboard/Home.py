import streamlit as st

st.set_page_config(page_title="KMRL Induction Planner", layout="wide")

# --- Custom CSS for Train Animation with Wheels + Track ---
st.markdown(
    """
    <style>
    body {
        margin: 0;
        padding: 0;
        overflow-x: hidden;
    }

    .train-container {
        position: relative;
        height: 300px;
        margin-top: 40px;
        overflow: hidden;
    }

    .train {
        position: absolute;
        left: -500px;
        bottom: 40px;  /* train sits on track */
        width: 500px;
        height: 120px;
        background: navy;
        border-radius: 10px;
        display: flex;
        align-items: center;
        justify-content: space-evenly;
        color: white;
        font-weight: bold;
        animation: moveTrain 6s linear infinite;
    }

    .window {
        width: 60px;
        height: 60px;
        background: white;
        border-radius: 5px;
        margin: 0 5px;
    }

    .wheels {
        position: absolute;
        bottom: -25px;
        width: 100%;
        display: flex;
        justify-content: space-around;
        padding: 0 20px;
    }

    .wheel {
        width: 40px;
        height: 40px;
        background: black;
        border-radius: 50%;
        border: 3px solid gray;
        animation: spin 0.7s linear infinite;
    }

    /* Track */
    .track {
        position: absolute;
        bottom: 0;
        left: 0;
        width: 100%;
        height: 40px;
        background: #555;
        display: flex;
        align-items: center;
        justify-content: space-between;
        overflow: hidden;
    }

    .sleeper {
        width: 40px;
        height: 10px;
        background: #333;
        margin: 0 10px;
    }

    @keyframes moveTrain {
        0% { left: -500px; }
        100% { left: 120%; }
    }

    @keyframes spin {
        from { transform: rotate(0deg); }
        to { transform: rotate(360deg); }
    }
    </style>
    """,
    unsafe_allow_html=True
)

# --- Title and Description ---
st.markdown(
    """
    <h1 style='text-align: center; color: navy;'>KMRL Induction Planner</h1>
    <p style='text-align: justify; font-size:18px; line-height:1.6;'>
    KMRL Induction Planner is an interactive web application designed to streamline the scheduling and management of train operations. 
    It allows users to plan train services efficiently by considering maintenance requirements, peak hour schedules, and operational constraints. 
    The platform provides detailed induction plans, visualizes service statuses, and offers CSV export functionality for reporting and analysis. 
    With integrated data previews and customizable parameters, the system supports informed decision-making for train operations, ensuring optimal resource utilization and improved operational efficiency.
    </p>
    """,
    unsafe_allow_html=True
)

# --- Train Animation with Track ---
st.markdown(
    """
    <div class="train-container">
        <div class="train">
            <div class="window"></div>
            <div class="window"></div>
            <div class="window"></div>
            <div class="window"></div>
            <div class="wheels">
                <div class="wheel"></div>
                <div class="wheel"></div>
                <div class="wheel"></div>
                <div class="wheel"></div>
            </div>
        </div>
        <div class="track">
            """ +
            "".join('<div class="sleeper"></div>' for _ in range(30)) +
            """
        </div>
    </div>
    """,
    unsafe_allow_html=True
)





