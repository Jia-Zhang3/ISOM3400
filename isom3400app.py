import time
import numpy as np
import pandas as pd
import streamlit as st
from streamlit_option_menu import option_menu

# ---------------------------------------------------------
# 1. SIDEBAR & OPTION MENU (st.sidebar, option_menu)
# ---------------------------------------------------------
with st.sidebar:
    selected = option_menu(
        menu_title="Cheat Sheet Menu",
        options=["Text & Inputs", "Layouts & Containers", "Data & Charts"],
        icons=["1-circle-fill", "2-circle-fill", "3-circle-fill"],
        menu_icon="emoji-smile-fill",
        default_index=0,
    )

# ---------------------------------------------------------
# 2. TOP-LEVEL TITLES & HEADINGS (st.title, st.markdown)
# ---------------------------------------------------------
st.title("ISOM3400 Streamlit Cheat Sheet Visualizer")
st.markdown("Interactive visual reference for **every** Streamlit function on your exam.")

# =========================================================
# PAGE 1: TEXT, INPUT WIDGETS & FEEDBACK
# =========================================================
if selected == "Text & Inputs":
    st.header("1. Text & Headings")
    st.subheader("st.title(), st.header(), st.subheader(), st.write(), st.markdown()")
    st.write("st.write() displays plain text, numbers, dictionaries, and DataFrames:")
    st.write({"Course": "ISOM3400", "Exam_Year": 2026})
    st.markdown("**Markdown** supports *italics*, **bold**, and bullet points.")

    st.header("2. Input Widgets & Feedback")

    # st.text_input()
    student_name = st.text_input("st.text_input() — Enter your name:", value="Alex")

    # st.number_input()
    age = st.number_input(
        "st.number_input() — Enter a number:",
        min_value=0,
        max_value=120,
        value=21,
    )

    # st.slider()
    threshold = st.slider(
        "st.slider() — Select a threshold:",
        min_value=0,
        max_value=100,
        value=50,
    )

    # st.selectbox()
    region = st.selectbox(
        "st.selectbox() — Choose a region:",
        options=["Kowloon", "Hong Kong Island", "New Territories"],
    )

    # st.metric()
    st.metric(label="st.metric() — Selected Threshold", value=f"{threshold}%", delta="+5%")

    # st.button() + st.success()
    if st.button("st.button() — Submit Inputs"):
        st.success(
            f"st.success() — Saved! Name: {student_name}, Age: {age}, "
            f"Region: {region}, Threshold: {threshold}"
        )

# =========================================================
# PAGE 2: LAYOUTS & DYNAMIC CONTAINERS
# =========================================================
elif selected == "Layouts & Containers":
    st.header("3. Columns Layout — st.columns()")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.subheader("Column 1")
        st.write("Revenue: HK$ 1.2M")
    with col2:
        st.subheader("Column 2")
        st.write("Revenue: HK$ 1.5M")
    with col3:
        st.subheader("Column 3")
        st.write("Revenue: HK$ 1.3M")

    st.header("4. Tabs Layout — st.tabs()")
    tab1, tab2, tab3 = st.tabs(["Sales Data", "Customer Insights", "Market Trends"])
    with tab1:
        st.write("Tab 1 content: Quarterly sales summary.")
    with tab2:
        st.write("Tab 2 content: High customer satisfaction.")
    with tab3:
        st.write("Tab 3 content: Eco-friendly demand rising.")

    st.header("5. Collapsible Section — st.expander()")
    with st.expander("Click to expand — st.expander()"):
        st.write("Hidden details stay collapsed until the user clicks the header.")

    st.header("6. Dynamic Single-Element Container — st.empty()")
    if st.button("Run st.empty() Loading Simulation"):
        placeholder = st.empty()
        for i in range(1, 6):
            placeholder.write(f"Loading data... {i * 20}% complete")
            time.sleep(0.3)
        placeholder.success("Data loading complete!")

# =========================================================
# PAGE 3: PANDAS TABLES & CHARTS
# =========================================================
elif selected == "Data & Charts":
    st.header("7. Tables & Filtering — st.dataframe(), st.table(), st.data_editor()")

    # Sample Pandas DataFrame + NumPy
    df = pd.DataFrame({
        "Month": ["Jan", "Feb", "Mar", "Apr"],
        "Sales": [1200, 1800, 900, 1500],
        "Random_Target": np.random.randint(800, 1600, size=4),
    })

    min_sales = st.slider("Filter minimum sales:", min_value=0, max_value=2000, value=1000)
    filtered_df = df[df["Sales"] >= min_sales]

    st.subheader("st.dataframe() — Interactive & Non-Editable (Most Common on Exam)")
    st.dataframe(data=filtered_df)

    st.subheader("st.table() — Static Table (No Sorting/Scrolling)")
    st.table(data=filtered_df)

    st.subheader("st.data_editor() — Editable Table")
    edited_df = st.data_editor(data=filtered_df)

    st.write(f"Total filtered sales: **{filtered_df['Sales'].sum()}**")

    st.header("8. Charts — st.bar_chart() & st.line_chart()")
    chart_series = filtered_df.set_index("Month")["Sales"]

    st.subheader("st.bar_chart()")
    st.bar_chart(data=chart_series)

    st.subheader("st.line_chart()")
    st.line_chart(data=chart_series, height=250)
