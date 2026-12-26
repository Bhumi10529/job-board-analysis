# 📊 Job Board Analytics

An interactive data analytics project that explores job applications, hiring performance, application sources, shortlisting trends, and recruiter response times.

## 📌 Project Overview

The **Job Board Analytics Dashboard** analyzes job application data to identify hiring patterns and understand which factors are associated with better recruitment outcomes.

The project combines Python-based data analysis with an interactive Streamlit dashboard to present meaningful insights through visualizations and KPIs.

## 🎯 Project Objectives

- Analyze application and hiring trends.
- Compare hiring performance across job categories.
- Identify the most effective application sources.
- Study the relationship between application completion and shortlisting.
- Compare recruiter response times for paid and unpaid applications.
- Present insights through an interactive dashboard.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data analysis |
| Pandas | Data cleaning and manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Plotly | Interactive charts |
| Streamlit | Interactive dashboard |

## 📊 Dashboard Features

- **KPI Overview:** Total applications, total hires, shortlisting rate and median reply time.
- **Hiring Source Performance:** Compares hiring rates across application sources.
- **Role Category Analysis:** Examines applications across different job categories.
- **Application Distribution:** Visualizes the distribution of applications.
- **Shortlisting Analysis:** Compares shortlisting rates based on application completion.
- **Response Time Analysis:** Compares paid and unpaid application response times.
- **Interactive Filters:** Filter results by role category, application source and work mode.

## 🔍 Key Findings

Based on the current dataset analysis:

- Total applications: 1,200
- Total hires: 64
- Overall shortlisting rate: 22.42%
- Median reply time: 4 days
- Completing all four application steps is associated with a higher shortlisting rate.
- Referral and email sources show different hiring performance across role categories.
- Paid applications have a shorter median reply time than unpaid applications.

## 📁 Project Structure

```text
job-board-analysis/
│
├── .github/
├── analysis.py
├── app.py
├── cleaned_applications.csv
├── job-board-applications.csv
├── manager_note.md
├── requirements.txt
├── README.md
└── shortlisting_analysis.png
```

## ⚙️ Installation & Setup

**1. Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**2. Open the project folder**

```bash
cd job-board-analysis
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Run the data analysis**

```bash
python analysis.py
```

**5. Launch the interactive dashboard**

```bash
python -m streamlit run app.py
```

The dashboard will open in your browser at `http://localhost:8501`.


## 💡 Skills Demonstrated

- Data Cleaning and Preprocessing
- Exploratory Data Analysis (EDA)
- Data Aggregation and Grouping
- Data Visualization
- Interactive Dashboard Development
- Business Insights and Interpretation
- Python Programming

## 👩‍💻 Project Information

**Project:** Job Board Analytics  
**Category:** Data Analytics  
**Tools:** Python, Pandas, Plotly, Streamlit

---

*This project demonstrates the application of data analytics techniques to recruitment and hiring performance data.*