# UNT Nutrition Perception Research

**Study:** University of North Texas — Student Nutrition Perception and Campus Dining Experience  
**Course:** ANTH 5031 — Qualitative Research Methods  
**Analyst:** Amber Davis, MA Interaction Design | University of North Texas  
**Method:** Semi-structured in-depth interviews; reflexive thematic analysis (Braun & Clarke, 2006)  
**Software:** MAXQDA 24  
**Sample:** n=18 UNT undergraduate students  
**IRB Status:** IRB-approved class research project  

---

## Research Question

How do UNT students perceive campus dining, and what structural factors shape their food choices and nutritional outcomes?

---

## Methods Overview

Eighteen UNT students participated in semi-structured in-depth interviews covering campus dining routines, dietary needs and accommodations, value perception, and satisfaction. Interviews were recorded and transcribed. Full transcripts were coded in MAXQDA 24 using a reflexive thematic analysis approach — codes emerged from the data rather than from a predetermined framework.

Eighteen substantive codes were developed across five categories: convenience and access, cost and value, dietary accommodation, social and cultural dimensions, and sustainability awareness. Six themes were constructed through iterative memo-writing and code clustering.

---

## Key Findings

| Finding | Implication |
|---|---|
| Proximity outweighs preference in daily dining decisions | Access and hours improvements have more impact than quality alone |
| 2–4 PM closure gap and weekend shortages are high-frequency friction points | Extended hours at allergen-accommodating venues would address the most common complaint |
| Students with dietary restrictions navigate a double burden: fewer options at full cost | Granular labeling, staff training, and flexible plan pricing are equity issues |
| Cultural food options are present but experienced as inauthentic | Authentic cultural representation requires student input, not event-based programming |
| Cost is the primary mechanism of exit from campus dining | Plan tiering and flexible structures could retain at-risk dining participants |
| Sustainability programs are valued but largely invisible | Experiential communication (events, traceability) converts awareness better than signage |

---

## Six Themes

1. **Convenience Governs Daily Food Decisions** — Location and schedule override preference, quality, and nutrition in most daily choices.

2. **Cost Structures Access and Choice** — Meal plan pricing drives students toward grocery alternatives, especially upper-division and off-campus students.

3. **Dietary Accommodation: Gaps Between Policy and Practice** — Written accommodation exists; lived experience of cross-contamination, poor labeling, and limited safe venues tells a different story.

4. **Menu Variety and Cultural Representation** — Students value rotating menus and request authentic cultural food consistently present, not only for designated events.

5. **Dining as Social Infrastructure** — For residential students, particularly in the first two years, dining is where community forms. This function erodes as students move off campus.

6. **Sustainability Awareness Without Systemic Integration** — UNT's aquaponics, Leaning Green Fund, and food preservation programs are meaningful to students who know about them — and unknown to most.

---

## Repository Structure

```
unt-nutrition-perception-research-repo/
├── data/
│   └── coded_excerpts.csv          # 65 coded excerpts; 8 participants; 18 primary codes
├── analysis/
│   ├── codebook.md                 # 18 substantive code definitions with anchoring examples
│   ├── themes.md                   # 6 themes with evidence and design implications
│   └── analyze.py                  # Python script: 5 charts from coded_excerpts.csv
├── findings/
│   ├── key-findings.md             # 6 findings with evidence and implications
│   └── summary.md                  # Plain-language narrative for general audience
├── instruments/
│   └── interview-guide.md          # 18-question semi-structured guide; participant log
├── outputs/                        # Generated charts (run analyze.py)
└── README.md
```

---

## Participants

| ID | Year | Gender | Housing | Dietary Need |
|---|---|---|---|---|
| P01 (Brenda) | Junior | Female | Off-campus | Pescatarian |
| P02 (Jorge) | Freshman | Male | On-campus | Gluten-sensitivity |
| P03 | Senior | Female | On-campus | Celiac disease |
| P05 | Sophomore | Male | On-campus | None |
| P07 | Sophomore | Male | On-campus | Gluten-sensitivity |
| P08 | Junior | Female | Off-campus | None |
| P10 | Senior | Male | On-campus | None |
| P12 | Junior | Female | Off-campus | None |

*Pseudonyms assigned for in-depth participants. Non-pseudonymized participants identified by assigned study ID only. Full participant log in `instruments/interview-guide.md`.*

---

## Running the Analysis

```bash
cd analysis
python3 analyze.py
```

Requires: `pandas`, `matplotlib`  
Outputs saved to `outputs/`:

| File | Description |
|---|---|
| `01_code_frequency.png` | All primary codes ranked by frequency |
| `02_theme_distribution.png` | Six themes by excerpt count |
| `03_codes_by_housing.png` | Top 10 codes split by residential vs. commuter status |
| `04_theme_by_year.png` | Theme distribution across academic years |
| `05_accommodation_by_dietary_need.png` | Accommodation-related codes by dietary need |

---

## Methodological Note

This study uses **reflexive thematic analysis** (Braun & Clarke, 2006), which treats the researcher as an active participant in meaning-making rather than a neutral extractor of themes from data. Themes are constructed interpretations grounded in the data — not descriptions of what the data "contains." This approach is appropriate for research concerned with understanding how students experience and make sense of campus systems, not merely what they report doing.

Coding was conducted in MAXQDA 24. The codebook was developed inductively from transcripts, then refined through analytic memos and inter-session review.

---

## Citation

Davis, A. (2024). *Student Nutrition Perception and Campus Dining Experience* [IRB-approved class research project]. University of North Texas, ANTH 5031.
