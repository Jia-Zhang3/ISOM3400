import time
import numpy as np
import pandas as pd
import streamlit as st
from streamlit_option_menu import option_menu

with st.sidebar:
    page = option_menu(
        menu_title="Main Menu",
        options=["Dashboard", "Simulation"],
        icons=["speedometer2", "sliders"],
        default_index=0,
    )

st.title("Operations & Sales Hub")

if page == "Dashboard":
    col1, col2 = st.columns(2)
    with col1:
        st.metric(label="Total Revenue", value="HK$ 48,000", delta="+12%")
    with col2:
        st.metric(label="Active Orders", value="320", delta="+8%")

    tab1, tab2 = st.tabs(["Trend Chart", "Data Notes"])
    with tab1:
        df = pd.DataFrame({"Week": ["W1", "W2", "W3", "W4"], "Orders": [70, 85, 75, 90]})
        st.line_chart(df.set_index("Week")["Orders"])
    with tab2:
        with st.expander("Methodology"):
            st.write("Data aggregated from regional POS systems.")

elif page == "Simulation":
    target = st.number_input("Target daily units", min_value=10, max_value=200, value=50)
    if st.button("Run Forecast"):
        status = st.empty()
        status.write("Simulating...")
        time.sleep(0.5)
        status.success("Forecast ready!")
        sim_data = np.random.randint(10, target + 1, size=5)
        st.write(sim_data)
