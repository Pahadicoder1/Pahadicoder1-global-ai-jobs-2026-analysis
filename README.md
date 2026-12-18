# Global AI Jobs 2026 – Power BI Dashboard

An interactive Power BI dashboard built on 5,000 global AI job postings. I cleaned
the raw data with Python (Pandas), then used Power BI and DAX to analyze salary,
skills, hiring difficulty and company trends.

## Tools Used

- **Python (Pandas)** – data exploration and cleaning
- **Power BI Desktop** – dashboard and visuals
- **DAX** – measures (Total AI Jobs, Average Salary, etc.) and a calculated column (Work Mode)
- **Power BI features** – slicers with Sync Slicers, Top N filters, data labels

## Data Cleaning (Python)

- Explored the data with `head()`, `describe()` and `dtypes`
- Checked for duplicate rows and missing values
- Renamed columns with `%` in the name (e.g. `Remote_Work_%` → `Remote Work Percentage`)
- Filled blank `Required_Certifications` with "No Certification Required"
- Saved the result as `global_ai_jobs_2026_cleaned.csv`

## Dashboard Pages

1. **Executive Overview** – KPI cards, top job titles, top industries, top hiring countries
2. **Salary Insights** – salary by country, experience, job type, industry and work mode
3. **Skills & Hiring Trends** – top skills, certifications, hiring difficulty, monthly postings
4. **Company & Hiring Trends** – AI investment, top companies, company size, education

**Interactivity:** Country, Industry and Experience Level slicers on Page 1 are
synced, so they filter all four pages.

## Key Insights

### Overview
- The dataset has **5,000 unique job postings**.
- Average salary is about **$158K**, average hiring difficulty is **6.30 / 10**,
  and the average job has **10 openings**.
- **Technology** (184), **Transportation** (180) and **Retail** (177) have the most postings.
- **Sweden** (60), **UAE** (57) and **Ukraine** (54) are the top hiring countries.

### Salary
- **United States** pays the most (~$227K), then the **UK** (~$177K) and **UAE** (~$156K).
  Vietnam is the lowest of the top five (~$104K).
- Seniority matters most: **Executive (~$0.35M) earns about 5x more than Entry level (~$0.07M)**.
- Job type (157K–163K) and work mode (on-site ~$162K, hybrid ~$158K, fully remote ~$158K)
  make very little difference, so remote jobs do not pay less.
- Technology (~$168K) and Robotics (~$164K) lead on average salary.

### Skills and Hiring
- **Python is required in about 80% of jobs (4,008 of 5,000)**. SQL, PyTorch, Research
  and AWS/GCP each appear in only about 750–775 jobs.
- Certification demand is almost equal across DeepLearning.ai, AWS, Google ML and Azure AI
  (792–850 jobs).
- Hiring difficulty is similar across industries (6.1–6.5), with Agriculture slightly highest.
- Job postings are steady all year (about 390–434 per month), with no big seasonal swing.

### Companies
- **Large companies (501–5000 employees)** post the most jobs (40.7%).
- **Master's degree** is required in 54.8% of jobs, followed by PhD (25.6%) and Bachelor's (14.7%).
- Top posting companies are Lyft (106), Alibaba (102) and Hitachi (99).
- Average AI investment is similar across industries (~$234M–$257M), highest in Pharmaceuticals.

## Problems I Solved

- **Inflated counts:** The table had 28,804 rows but only 5,000 unique Job IDs (a job
  appears in several rows). Plain counts showed ~28.8K, so I used **Count (Distinct)** /
  a DISTINCTCOUNT measure.
- **Unreadable remote chart:** Remote Work Percentage was numeric, so I created a DAX
  calculated column (On-site / Hybrid / Fully Remote).
- **Misleading axes:** Some charts used Sum instead of Average, and one trend chart did
  not start at 0. I fixed both so the visuals are not exaggerated.

## Screenshots

![Executive Overview](images/Executive Overview.png)
![Salary Insights](images/Salary Insights.png)
![Skills and Hiring Trends](images/Skills & Hiring.png)
![Company and Hiring Trends](images/Company & Hiring Trends.png)

## Files

- `cleaning.py` – Python cleaning script
- `global_ai_jobs_2026_cleaned.csv` – cleaned dataset
- `dashboard.pbix` – Power BI file

## What I Learned

- The difference between Count and Count (Distinct), and why it matters.
- Measures vs calculated columns in DAX.
- Checking the data before building charts, and checking whether chart totals make sense.
- (Add 1–2 lines of your own here.)
