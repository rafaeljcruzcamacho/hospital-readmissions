# Hospital Readmissions Analysis

**Author:** Rafael Cruz-Camacho  
**Tools:** Python (pandas), Power BI  
**Status:** In Progress

## Objective
Analyze patient data from 130 US hospitals to identify the key risk factors
driving 30-day hospital readmissions — a major cost and quality issue in healthcare.

## Questions We're Answering
1. What is the overall readmission rate?
2. Which age groups are readmitted most?
3. Which primary diagnoses carry the highest readmission risk?
4. Do prior emergency/inpatient visits predict readmission?
5. What are the top 3 actionable recommendations?

## Project Structure
```
hospital-readmissions/
├── data/
│   ├── raw/                     # Original downloaded dataset
│   └── clean/
│       └── readmissions_clean.csv   # Cleaned data for Power BI
├── notebooks/
│   └── analysis.py              # Python analysis script
├── dashboard/                   # Power BI screenshots
├── reports/
│   └── findings.md              # Written summary
└── README.md
```

## How to Run
```bash
cd hospital-readmissions
python notebooks/analysis.py
```

## Dataset
Source: Kaggle — Hospital Readmissions dataset (derived from UCI Diabetes 130-US hospitals)
Link: https://www.kaggle.com/datasets/dubradave/hospital-readmissions
Records: 25,000 patient visits across 130 US hospitals
