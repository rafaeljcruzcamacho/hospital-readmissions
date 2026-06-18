# Hospital Readmissions Analysis — Findings

**Author:** Rafael Cruz-Camacho  
**Date:** June 2026  
**Dataset:** 25,000 patient visits across 130 US hospitals

---

## Key Findings

### 1. Overall Readmission Rate
- **47.0%** of patients (11,754 out of 25,000) were readmitted within 30 days.
- This is well above the national average (~15%), reflecting a high-risk patient population.

### 2. Readmission Rate by Age Group
| Age Group | Total Patients | Readmitted | Rate |
|-----------|---------------|------------|------|
| [40-50)   | 2,532         | 1,127      | 44.5% |
| [50-60)   | 4,452         | 1,966      | 44.2% |
| [60-70)   | 5,913         | 2,770      | 46.8% |
| [70-80)   | 6,837         | 3,336      | **48.8%** |
| [80-90)   | 4,516         | 2,239      | **49.6%** |
| [90-100)  | 750           | 316        | 42.1% |

**Insight:** Readmission risk increases steadily with age, peaking in the 80-90 age group at 49.6%.

### 3. Readmission Rate by Primary Diagnosis
| Diagnosis       | Rate |
|----------------|------|
| Diabetes        | **53.6%** — highest |
| Respiratory     | 49.1% |
| Circulatory     | 47.9% |
| Digestive       | 47.4% |
| Musculoskeletal | 39.5% — lowest |

**Insight:** Diabetes patients are readmitted at the highest rate — 6 points above the overall average.

### 4. Prior Visits are the Strongest Predictor
| Prior Visits         | Readmission Rate |
|---------------------|-----------------|
| No prior visits      | 38.9% |
| Had prior inpatient/ER visits | **60.1%** |

**Insight:** Patients with prior emergency or inpatient visits are 21 percentage points more likely to be readmitted. This is the single strongest risk signal in the dataset.

### 5. Hospital Stay Length Has Minimal Impact
- Readmitted patients averaged **4.6 days** in hospital
- Non-readmitted patients averaged **4.3 days**
- The difference is small — length of stay alone is not a reliable predictor of readmission.

### 6. Diabetes Medication
- Patients on diabetes medication: **48.7%** readmission rate
- Patients not on diabetes medication: **41.4%** readmission rate
- Suggests medication complexity or disease severity as a contributing factor.

---

## Recommendations

1. **Flag patients with prior inpatient/ER visits for intensive discharge planning** — at 60.1% readmission rate, this group needs follow-up care coordination before leaving the hospital.

2. **Prioritize post-discharge outreach for diabetes and respiratory patients** — these diagnoses carry the highest readmission rates and are manageable with better chronic care programs.

3. **Target patients aged 70–90 for home care follow-up** — this age band has the highest readmission volume (11,353 patients combined) and rates approaching 50%.

---

## Dashboard
*[Add Power BI screenshot or published link here]*
