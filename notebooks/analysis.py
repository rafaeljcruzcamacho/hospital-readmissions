"""
Hospital Readmissions Analysis
Author: Rafael Cruz-Camacho
Dataset: Hospital Readmissions (Kaggle - dubradave)
Source: Derived from UCI Diabetes 130-US hospitals dataset

Run from project root:
    python notebooks/analysis.py

Output:
    data/clean/readmissions_clean.csv  --> import into Power BI
"""

import pandas as pd
import os

# ── Paths ─────────────────────────────────────────────────────
RAW_DIR   = os.path.join(os.path.dirname(__file__), '..', 'data', 'raw')
CLEAN_DIR = os.path.join(os.path.dirname(__file__), '..', 'data', 'clean')

raw_path = os.path.join(RAW_DIR, 'hospital_readmissions.csv')
print(f"Loading: {raw_path}\n")

# ── Load ──────────────────────────────────────────────────────
df = pd.read_csv(raw_path)
print(f"Shape: {df.shape[0]:,} rows x {df.shape[1]} columns\n")

# ── Clean ─────────────────────────────────────────────────────

# Convert readmitted to binary (yes=1, no=0)
df['readmitted_flag'] = (df['readmitted'] == 'yes').astype(int)

# Clean up age brackets into a sortable midpoint number
age_midpoint = {
    '[0-10)':   5,  '[10-20)': 15, '[20-30)': 25,
    '[30-40)': 35,  '[40-50)': 45, '[50-60)': 55,
    '[60-70)': 65,  '[70-80)': 75, '[80-90)': 85,
    '[90-100)': 95
}
df['age_midpoint'] = df['age'].map(age_midpoint)

# Flag patients who had prior emergency/inpatient visits (high-risk indicator)
df['prior_visits'] = df['n_inpatient'] + df['n_emergency']
df['high_risk'] = (df['prior_visits'] > 0).astype(int)

# Clean medical specialty - group rare ones as 'Other'
top_specialties = df['medical_specialty'].value_counts().nlargest(10).index
df['specialty_grouped'] = df['medical_specialty'].apply(
    lambda x: x if x in top_specialties else 'Other'
)

print("=== CLEANING DONE ===\n")

# ── Analysis 1: Overall readmission rate ─────────────────────
total        = len(df)
readmitted   = df['readmitted_flag'].sum()
readmit_pct  = readmitted / total * 100
print(f"Total patients       : {total:,}")
print(f"Readmitted           : {readmitted:,}  ({readmit_pct:.1f}%)\n")

# ── Analysis 2: Readmission rate by age group ─────────────────
print("=== Readmission Rate by Age Group ===")
age_order = df.groupby('age')['age_midpoint'].first()
age_summary = (
    df.groupby('age')['readmitted_flag']
    .agg(total='count', readmitted='sum')
    .assign(readmit_rate_pct=lambda x: (x['readmitted'] / x['total'] * 100).round(1))
)
age_summary = age_summary.join(age_order).sort_values('age_midpoint')
print(age_summary[['total', 'readmitted', 'readmit_rate_pct']].to_string())
print()

# ── Analysis 3: Readmission rate by primary diagnosis ────────
print("=== Readmission Rate by Primary Diagnosis (diag_1) ===")
diag_summary = (
    df.groupby('diag_1')['readmitted_flag']
    .agg(total='count', readmitted='sum')
    .assign(readmit_rate_pct=lambda x: (x['readmitted'] / x['total'] * 100).round(1))
    .sort_values('readmit_rate_pct', ascending=False)
)
print(diag_summary.to_string())
print()

# ── Analysis 4: Readmission by medical specialty ─────────────
print("=== Readmission Rate by Medical Specialty (Top 10) ===")
spec_summary = (
    df.groupby('specialty_grouped')['readmitted_flag']
    .agg(total='count', readmitted='sum')
    .assign(readmit_rate_pct=lambda x: (x['readmitted'] / x['total'] * 100).round(1))
    .sort_values('readmit_rate_pct', ascending=False)
)
print(spec_summary.to_string())
print()

# ── Analysis 5: Does longer hospital stay reduce readmissions? 
print("=== Avg Hospital Stay: Readmitted vs Not Readmitted ===")
stay_summary = df.groupby('readmitted')['time_in_hospital'].mean().round(1)
print(stay_summary.to_string())
print()

# ── Analysis 6: Impact of prior visits on readmission ────────
print("=== Readmission Rate: Prior Visits vs None ===")
risk_summary = (
    df.groupby('high_risk')['readmitted_flag']
    .agg(total='count', readmitted='sum')
    .assign(readmit_rate_pct=lambda x: (x['readmitted'] / x['total'] * 100).round(1))
)
risk_summary.index = risk_summary.index.map({0: 'No prior visits', 1: 'Had prior visits'})
print(risk_summary.to_string())
print()

# ── Analysis 7: Diabetes medication & readmission ────────────
print("=== Readmission Rate by Diabetes Medication ===")
med_summary = (
    df.groupby('diabetes_med')['readmitted_flag']
    .agg(total='count', readmitted='sum')
    .assign(readmit_rate_pct=lambda x: (x['readmitted'] / x['total'] * 100).round(1))
)
print(med_summary.to_string())
print()

# ── Export for Power BI ───────────────────────────────────────
clean_df = df[[
    'age', 'age_midpoint', 'time_in_hospital',
    'n_lab_procedures', 'n_medications',
    'n_inpatient', 'n_emergency', 'prior_visits',
    'medical_specialty', 'specialty_grouped',
    'diag_1', 'diag_2', 'diabetes_med',
    'glucose_test', 'A1Ctest', 'change',
    'readmitted', 'readmitted_flag', 'high_risk'
]].copy()

out_path = os.path.join(CLEAN_DIR, 'readmissions_clean.csv')
clean_df.to_csv(out_path, index=False)
print(f"Clean data exported --> {out_path}")
print(f"   Rows: {len(clean_df):,}   Columns: {len(clean_df.columns)}")
print("\nNext step: Open Power BI Desktop and connect to that CSV.")
