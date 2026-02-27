import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="District Surveillance Dashboard", layout="wide")

st.title("District Health Surveillance Dashboard")
st.markdown("### Reporting Facilities")

facilities = [
    "Begi Health Center",
    "Kobor Health Center",
    "Gunfi Health Center",
    "Tulu Health Center",
    "Shombo Health Center",
    "Lalo Comprehensive Health Post"
]

st.write(facilities)

# Upload DHIS File
uploaded_file = st.file_uploader("Upload DHIS2 Export (CSV or Excel)", type=["csv", "xlsx"])

if uploaded_file is not None:

    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    st.subheader("Raw Data Preview")
    st.dataframe(df)

    st.sidebar.header("Filter Options")

    # Facility Filter
    if "Facility" in df.columns:
        selected_facility = st.sidebar.multiselect(
            "Select Health Facility",
            options=df["Facility"].unique(),
            default=df["Facility"].unique()
        )
        df = df[df["Facility"].isin(selected_facility)]

    # Disease Filter
    if "Disease" in df.columns:
        selected_disease = st.sidebar.multiselect(
            "Select Disease",
            options=df["Disease"].unique(),
            default=df["Disease"].unique()
        )
        df = df[df["Disease"].isin(selected_disease)]

    # Date Filter
    if "Date" in df.columns:
        df["Date"] = pd.to_datetime(df["Date"])
        start_date = st.sidebar.date_input("Start Date", df["Date"].min())
        end_date = st.sidebar.date_input("End Date", df["Date"].max())
        df = df[(df["Date"] >= pd.to_datetime(start_date)) &
                (df["Date"] <= pd.to_datetime(end_date))]

    st.subheader("Filtered Data")
    st.dataframe(df)

    if "Disease" in df.columns and "Cases" in df.columns:
        st.subheader("Disease Distribution")
        fig1 = px.bar(
            df,
            x="Disease",
            y="Cases",
            color="Disease",
            title="Total Cases by Disease"
        )
        st.plotly_chart(fig1, use_container_width=True)

    if "Date" in df.columns and "Cases" in df.columns:
        st.subheader("Trend Over Time")
        trend_df = df.groupby("Date")["Cases"].sum().reset_index()
        fig2 = px.line(
            trend_df,
            x="Date",
            y="Cases",
            markers=True,
            title="Disease Trend Over Time"
        )
        st.plotly_chart(fig2, use_container_width=True)

    if "Facility" in df.columns and "Cases" in df.columns:
        st.subheader("Facility Comparison")
        facility_df = df.groupby("Facility")["Cases"].sum().reset_index()
        fig3 = px.pie(
            facility_df,
            names="Facility",
            values="Cases",
            title="Cases Distribution by Facility"
        )
        st.plotly_chart(fig3, use_container_width=True)

else:
    st.info("Please upload DHIS data to begin analysis.")