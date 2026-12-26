
import pandas as pd

# Load dataset
df = pd.read_csv("job-board-applications.csv")

# Display basic information
print("DATASET OVERVIEW")
print("----------------")

print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])

print("\nColumn Names:")
print(df.columns.tolist())

print("\nFirst 5 Records:")
print(df.head())

print("\nDuplicate Records:", df.duplicated().sum())

print("\nMissing Values:")
print(df.isnull().sum())


# STEP 4: DATA CLEANING

print("\nDATA CLEANING STARTED")

# 1. Remove duplicate records
df = df.drop_duplicates()

# 2. Standardize work mode
df["work_mode"] = (
    df["work_mode"].str.strip().str.lower()
)

# 3. Handle missing source values
df["source"] = df["source"].fillna("unknown")

# 4. Standardize Yes/No columns
for col in ["shortlisted", "interviewed", "hired"]:
    df[col] = df[col].str.strip().str.lower()

# 5. Convert application date
df["applied_on"] = pd.to_datetime(df["applied_on"])

# 6. Keep missing reply days as missing
# Do not replace them with zero

# Save cleaned dataset
df.to_csv("cleaned_applications.csv", index=False)

print("\nDATA CLEANING COMPLETED")
print("Remaining Rows:", len(df))
print("Remaining Duplicates:", df.duplicated().sum())

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

print("\nWork Mode Values:")
print(df["work_mode"].value_counts())

print("\nSource Values:")
print(df["source"].value_counts())


# QUESTION 1: OVERALL HIRING SOURCE ANALYSIS

print("\nQUESTION 1: HIRING SOURCE ANALYSIS")

# Create a numeric hiring indicator
df["hire_flag"] = (df["hired"] == "yes").astype(int)

# Calculate applications and hires by source
source_analysis = df.groupby("source").agg(
    total_applications=("application_id", "count"),
    total_hires=("hire_flag", "sum")
)

# Calculate hires per 100 applications
source_analysis["hires_per_100"] = (
    source_analysis["total_hires"] /
    source_analysis["total_applications"] * 100
)

# Sort results from highest to lowest
source_analysis = source_analysis.sort_values(
    by="hires_per_100", ascending=False
)

print("\nHiring Performance by Source:")
print(source_analysis.round(2))

# Best known source (excluding unknown)
known_sources = source_analysis.drop(index="unknown", errors="ignore")

print("\nBest Performing Source:")
print(known_sources["hires_per_100"].idxmax())


# QUESTION 1: ROLE CATEGORY COMPARISON

print("\nHIRING RATE BY ROLE CATEGORY")

# Calculate hiring rate for each role and source
role_analysis = df.pivot_table(
    index="role_category",
    columns="source",
    values="hire_flag",
    aggfunc="mean"
) * 100

# Exclude unknown source from comparison
role_analysis = role_analysis.drop(
    columns=["unknown"], errors="ignore"
)

print("\nHiring Rate (%) by Role and Source:")
print(role_analysis.round(2))

# Find the best source for each role
print("\nBest Source for Each Role:")

for role, rates in role_analysis.iterrows():
    best_source = rates.idxmax()
    best_rate = rates.max()

    print(
        role, ":", best_source,
        "-", round(best_rate, 2), "hires per 100 applications"
    )


# QUESTION 2: APPLICATION STEPS VS SHORTLISTING

print("\nQUESTION 2: SHORTLISTING ANALYSIS")

# Create two applicant groups
df["step_group"] = df["steps_done"].apply(
    lambda x: "Completed all 4 steps" if x == 4
    else "Completed fewer than 4 steps"
)

# Calculate total applicants and shortlisted applicants
step_analysis = df.groupby("step_group").agg(
    total_applicants=("application_id", "count"),
    shortlisted_count=(
        "shortlisted",
        lambda x: (x == "yes").sum()
    )
)

# Calculate shortlisting percentage
step_analysis["shortlisting_rate"] = (
    step_analysis["shortlisted_count"] /
    step_analysis["total_applicants"] * 100
)

print("\nShortlisting Performance:")
print(step_analysis.round(2))

# Calculate percentage-point difference
rate_all_four = step_analysis.loc[
    "Completed all 4 steps", "shortlisting_rate"
]

rate_less_four = step_analysis.loc[
    "Completed fewer than 4 steps", "shortlisting_rate"
]

difference = rate_all_four - rate_less_four

print("\nShortlisting Rate Difference:", round(difference, 2), "percentage points")

if difference > 0:
    print("Finding: Applicants completing all 4 steps are shortlisted more often.")
elif difference < 0:
    print("Finding: Applicants completing fewer than 4 steps are shortlisted more often.")
else:
    print("Finding: Both groups have the same shortlisting rate.")


# QUESTION 3: PAID VS UNPAID RESPONSE ANALYSIS

print("\nQUESTION 3: RESPONSE TIME ANALYSIS")

# Convert columns into numeric format
df["stipend_inr_month"] = pd.to_numeric(
    df["stipend_inr_month"], errors="coerce"
)

df["days_to_first_reply"] = pd.to_numeric(
    df["days_to_first_reply"], errors="coerce"
)

# Create paid and unpaid groups
df["payment_type"] = df["stipend_inr_month"].apply(
    lambda x: "Paid" if x > 0 else "Unpaid"
)

# Calculate response statistics
response_analysis = df.groupby("payment_type").agg(
    total_applications=("application_id", "count"),

    replied_applicants=(
        "days_to_first_reply",
        "count"
    ),

    median_reply_days=(
        "days_to_first_reply",
        "median"
    ),

    no_reply_count=(
        "days_to_first_reply",
        lambda x: x.isna().sum()
    )
)

# Calculate percentage of applicants with no reply
response_analysis["no_reply_percentage"] = (
    response_analysis["no_reply_count"] /
    response_analysis["total_applications"] * 100
)

print("\nPaid vs Unpaid Results:")
print(response_analysis.round(2))

# Compare median response times
paid_days = response_analysis.loc["Paid", "median_reply_days"]
unpaid_days = response_analysis.loc["Unpaid", "median_reply_days"]

print("\nMedian Reply Time Difference:")
print(round(paid_days - unpaid_days, 2), "days (Paid minus Unpaid)")


# STEP 10: PROFESSIONAL SHORTLISTING CHART

import matplotlib.pyplot as plt

# Get shortlisting rates
rates = step_analysis["shortlisting_rate"]

# Create chart
plt.figure(figsize=(9, 5))

bars = plt.bar(
    ["Completed all 4 steps", "Completed fewer than 4"],
    [
        rates["Completed all 4 steps"],
        rates["Completed fewer than 4 steps"]
    ],
    width=0.5
)

# Add percentage labels
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height + 1,
        f"{height:.2f}%",
        ha="center",
        fontsize=12,
        fontweight="bold"
    )

plt.title(
    "Impact of Application Completion on Shortlisting Rate",
    fontsize=13,
    fontweight="bold"
)

plt.ylabel("Shortlisting Rate (%)")
plt.xlabel("Application Completion Group")
plt.ylim(0, 60)
plt.grid(axis="y", linestyle="--", alpha=0.3)
plt.tight_layout()

# Save chart
plt.savefig("shortlisting_analysis.png", dpi=300)

plt.show()

print("\nChart saved as shortlisting_analysis.png")
