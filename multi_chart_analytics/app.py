import streamlit as st
import os
from core.data_loader import load_data
from core.data_summary import generate_summary
from charts.line_chart import plot_line_chart
from charts.bar_chart import plot_bar_chart
from charts.scatter_plot import plot_scatter_plot
from charts.histogram import plot_histogram
from charts.heatmap import plot_heatmap
from charts.pie_chart import plot_pie_chart

# Create output folders
os.makedirs("outputs/saved_charts", exist_ok=True)
os.makedirs("outputs/saved_data", exist_ok=True)

st.set_page_config(page_title="Multi-Chart Analytics System", layout="wide")

st.title("📊 Multi-Chart Analytics System")

uploaded_file = st.file_uploader("Upload CSV or Excel File", type=["csv", "xlsx"])

if uploaded_file:
    df = load_data(uploaded_file)

    st.success("Dataset Loaded Successfully!")

    st.subheader("Dataset Preview")
    st.dataframe(df.head())

    # Save uploaded file
    save_path = os.path.join("outputs/saved_data", uploaded_file.name)
    with open(save_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.subheader("Statistical Summary")
    summary = generate_summary(df)
    st.dataframe(summary)

    chart_type = st.selectbox(
        "Select Chart Type",
        ["Line Chart", "Bar Chart", "Scatter Plot", "Histogram", "Heatmap", "Pie Chart"]
    )

    numeric_columns = df.select_dtypes(include="number").columns.tolist()
    all_columns = df.columns.tolist()

    if chart_type in ["Line Chart", "Bar Chart", "Scatter Plot"]:
        x_col = st.selectbox("Select X-axis", all_columns)
        y_col = st.selectbox("Select Y-axis", numeric_columns)

    elif chart_type == "Histogram":
        column = st.selectbox("Select Column", numeric_columns)

    elif chart_type == "Pie Chart":
        column = st.selectbox("Select Column", all_columns)

    if st.button("Generate Chart"):

        if chart_type == "Line Chart":
            fig = plot_line_chart(df, x_col, y_col)

        elif chart_type == "Bar Chart":
            fig = plot_bar_chart(df, x_col, y_col)

        elif chart_type == "Scatter Plot":
            fig = plot_scatter_plot(df, x_col, y_col)

        elif chart_type == "Histogram":
            fig = plot_histogram(df, column)

        elif chart_type == "Heatmap":
            fig = plot_heatmap(df)

        elif chart_type == "Pie Chart":
            fig = plot_pie_chart(df, column)

        st.pyplot(fig)

        # Save chart
        chart_path = f"outputs/saved_charts/{chart_type}.png"
        fig.savefig(chart_path)
        st.success(f"Chart saved at: {chart_path}")