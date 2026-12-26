
import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="Job Board Analytics",
    page_icon="📊",
    layout="wide"
)

# Load dataset
@st.cache_data
def load_data():
    df = pd.read_csv("cleaned_applications.csv")
    df["applied_on"] = pd.to_datetime(df["applied_on"])
    return df

df = load_data()

# Dashboard heading
st.title("📊 Job Board Analytics Dashboard")
st.caption("Application & Hiring Performance | July - September 2026")

st.divider()

# Sidebar filters
st.sidebar.header("Dashboard Filters")

roles = st.sidebar.multiselect(
    "Select Role Category",
    sorted(df["role_category"].dropna().unique()),
    default=sorted(df["role_category"].dropna().unique())
)

sources = st.sidebar.multiselect(
    "Select Application Source",
    sorted(df["source"].dropna().unique()),
    default=sorted(df["source"].dropna().unique())
)

work_modes = st.sidebar.multiselect(
    "Select Work Mode",
    sorted(df["work_mode"].dropna().unique()),
    default=sorted(df["work_mode"].dropna().unique())
)

filtered = df[
    df["role_category"].isin(roles) &
    df["source"].isin(sources) &
    df["work_mode"].isin(work_modes)
]

# KPI calculations
total = len(filtered)
hires = filtered["hired"].astype(str).str.lower().eq("yes").sum()
shortlisted = filtered["shortlisted"].astype(str).str.lower().eq("yes").sum()

shortlist_rate = (
    shortlisted / total * 100 if total else 0
)

median_reply = filtered["days_to_first_reply"].median()

# KPI cards
c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Applications", f"{total:,}")
c2.metric("Total Hires", f"{hires:,}")
c3.metric("Shortlisting Rate", f"{shortlist_rate:.2f}%")
c4.metric(
    "Median Reply Time",
    f"{median_reply:.1f} days" if pd.notna(median_reply) else "N/A"
)

st.divider()

# Hiring source analysis
st.subheader("Hiring Source Performance")

source_data = filtered.copy()
source_data["hired_flag"] = (
    source_data["hired"].astype(str).str.lower() == "yes"
).astype(int)

source_analysis = (
    source_data.groupby("source")
    .agg(
        applications=("application_id", "count"),
        hires=("hired_flag", "sum")
    )
    .reset_index()
)

source_analysis["hire_rate"] = (
    source_analysis["hires"] /
    source_analysis["applications"] * 100
)

fig1 = px.bar(
    source_analysis,
    x="source",
    y="hire_rate",
    text="hire_rate",
    color="hire_rate",
    title="Hires per 100 Applications",
    labels={
        "source": "Application Source",
        "hire_rate": "Hiring Rate (%)"
    },
    color_continuous_scale="Blues"
)

fig1.update_traces(texttemplate="%{text:.2f}%", textposition="outside")
fig1.update_layout(showlegend=False)

st.plotly_chart(fig1, width="stretch")

# Role category analysis
st.subheader("Role Category Performance")

role_data = (
    filtered.groupby("role_category")
    .agg(
        applications=("application_id", "count"),
        hires=("hired", lambda x: x.astype(str).str.lower().eq("yes").sum())
    )
    .reset_index()
)

col1, col2 = st.columns(2)

with col1:
    fig2 = px.bar(
        role_data,
        x="role_category",
        y="applications",
        color="role_category",
        title="Applications by Role Category"
    )
    st.plotly_chart(fig2, width="stretch")

with col2:
    fig3 = px.pie(
        role_data,
        names="role_category",
        values="applications",
        hole=0.55,
        title="Application Distribution"
    )
    st.plotly_chart(fig3, width="stretch")

# Application completion analysis
st.subheader("Application Completion vs Shortlisting")

completion = filtered.copy()

completion["completion_group"] = completion["steps_done"].apply(
    lambda x: "Completed All 4 Steps" if x == 4
    else "Completed Fewer Than 4 Steps"
)

completion["shortlisted_flag"] = (
    completion["shortlisted"].astype(str).str.lower() == "yes"
).astype(int)

completion_data = (
    completion.groupby("completion_group")
    .agg(
        applications=("application_id", "count"),
        shortlisted=("shortlisted_flag", "sum")
    )
    .reset_index()
)

completion_data["shortlist_rate"] = (
    completion_data["shortlisted"] /
    completion_data["applications"] * 100
)

fig4 = px.bar(
    completion_data,
    x="completion_group",
    y="shortlist_rate",
    text="shortlist_rate",
    title="Shortlisting Rate by Application Completion",
    labels={
        "completion_group": "Completion Group",
        "shortlist_rate": "Shortlisting Rate (%)"
    }
)

fig4.update_traces(texttemplate="%{text:.2f}%", textposition="outside")
st.plotly_chart(fig4, width="stretch")

# Paid vs unpaid response analysis
st.subheader("Paid vs Unpaid Response Time")

payment_data = filtered.copy()

payment_data["payment_type"] = payment_data[
    "stipend_inr_month"
].apply(lambda x: "Paid" if x > 0 else "Unpaid")

response_data = (
    payment_data.groupby("payment_type")
    .agg(
        median_reply_days=("days_to_first_reply", "median"),
        no_reply=("days_to_first_reply", lambda x: x.isna().sum()),
        applications=("application_id", "count")
    )
    .reset_index()
)

response_data["no_reply_percentage"] = (
    response_data["no_reply"] /
    response_data["applications"] * 100
)

fig5 = px.bar(
    response_data,
    x="payment_type",
    y="median_reply_days",
    color="payment_type",
    text="median_reply_days",
    title="Median First Reply Time"
)

st.plotly_chart(fig5, width="stretch")

st.subheader("Response Summary")
st.dataframe(response_data, width="stretch")

# Raw filtered data
with st.expander("View Filtered Application Data"):
    st.dataframe(filtered, width="stretch")

st.caption("Job Board Analytics | Data Analysis Portfolio Project")
