"""
UNT Nutrition Perception Research — Descriptive Analysis
Generates charts from coded_excerpts.csv
Run from the analysis/ directory: python3 analyze.py
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import os

DATA_PATH = "../data/coded_excerpts.csv"
OUTPUT_DIR = "../outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

df = pd.read_csv(DATA_PATH)

THEME_COLORS = {
    "Convenience Governs Daily Food Decisions": "#2196F3",
    "Cost Structures Access and Choice": "#FF9800",
    "Dietary Accommodation: Gaps Between Policy and Practice": "#E91E63",
    "Menu Variety and Cultural Representation": "#9C27B0",
    "Dining as Social Infrastructure": "#4CAF50",
    "Sustainability Awareness Without Systemic Integration": "#009688",
}

HOUSING_COLORS = {"On-campus": "#1565C0", "Off-campus": "#E65100"}

# ── Chart 1: Primary code frequency ──────────────────────────────────────────
code_counts = df["primary_code"].value_counts().sort_values(ascending=True)

fig, ax = plt.subplots(figsize=(10, 8))
bars = ax.barh(code_counts.index, code_counts.values, color="#455A64", edgecolor="white")
ax.set_xlabel("Number of excerpts", fontsize=11)
ax.set_title("Primary Code Frequency — UNT Nutrition Perception Research", fontsize=13, pad=12)
ax.bar_label(bars, padding=3, fontsize=9)
ax.spines[["top", "right"]].set_visible(False)
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/01_code_frequency.png", dpi=150, bbox_inches="tight")
plt.close()
print("Saved 01_code_frequency.png")

# ── Chart 2: Theme distribution ───────────────────────────────────────────────
theme_counts = df["theme"].value_counts()
colors = [THEME_COLORS.get(t, "#90A4AE") for t in theme_counts.index]

fig, ax = plt.subplots(figsize=(10, 6))
bars = ax.barh(
    [t.replace(" — ", "\n") for t in theme_counts.index],
    theme_counts.values,
    color=colors,
    edgecolor="white",
)
ax.set_xlabel("Number of excerpts", fontsize=11)
ax.set_title("Theme Distribution Across All Excerpts", fontsize=13, pad=12)
ax.bar_label(bars, padding=3, fontsize=10)
ax.spines[["top", "right"]].set_visible(False)
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/02_theme_distribution.png", dpi=150, bbox_inches="tight")
plt.close()
print("Saved 02_theme_distribution.png")

# ── Chart 3: Code frequency by housing status ─────────────────────────────────
housing_code = (
    df.groupby(["housing", "primary_code"])
    .size()
    .unstack(fill_value=0)
)

top_codes = df["primary_code"].value_counts().head(10).index
housing_code = housing_code.reindex(columns=top_codes, fill_value=0)

x = range(len(top_codes))
width = 0.35
fig, ax = plt.subplots(figsize=(13, 6))

for i, (housing_type, color) in enumerate(HOUSING_COLORS.items()):
    if housing_type in housing_code.index:
        vals = housing_code.loc[housing_type, top_codes]
        offset = (i - 0.5) * width
        ax.bar([xi + offset for xi in x], vals, width, label=housing_type, color=color, alpha=0.85)

ax.set_xticks(list(x))
ax.set_xticklabels([c.replace("_", "\n") for c in top_codes], fontsize=9)
ax.set_ylabel("Number of excerpts", fontsize=11)
ax.set_title("Top 10 Codes by Housing Status (On-campus vs. Off-campus)", fontsize=13, pad=12)
ax.legend(title="Housing", fontsize=10)
ax.spines[["top", "right"]].set_visible(False)
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/03_codes_by_housing.png", dpi=150, bbox_inches="tight")
plt.close()
print("Saved 03_codes_by_housing.png")

# ── Chart 4: Theme by participant year ────────────────────────────────────────
year_order = ["Freshman", "Sophomore", "Junior", "Senior"]
theme_year = (
    df.groupby(["year", "theme"])
    .size()
    .unstack(fill_value=0)
)
theme_year = theme_year.reindex(year_order, fill_value=0)

fig, ax = plt.subplots(figsize=(13, 6))
theme_year.plot(
    kind="bar",
    ax=ax,
    color=[THEME_COLORS.get(c, "#90A4AE") for c in theme_year.columns],
    edgecolor="white",
    width=0.7,
)
ax.set_xlabel("Academic Year", fontsize=11)
ax.set_ylabel("Number of excerpts", fontsize=11)
ax.set_title("Theme Distribution by Academic Year", fontsize=13, pad=12)
ax.set_xticklabels(year_order, rotation=0, fontsize=10)
ax.legend(
    title="Theme",
    bbox_to_anchor=(1.01, 1),
    loc="upper left",
    fontsize=8,
    title_fontsize=9,
)
ax.spines[["top", "right"]].set_visible(False)
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/04_theme_by_year.png", dpi=150, bbox_inches="tight")
plt.close()
print("Saved 04_theme_by_year.png")

# ── Chart 5: Dietary need vs. accommodation-related codes ────────────────────
accom_codes = ["dietary_restrictions", "cross_contamination", "dietary_labeling", "meal_plan_cost"]
accom_df = df[df["primary_code"].isin(accom_codes)]
accom_counts = accom_df.groupby(["dietary_need", "primary_code"]).size().unstack(fill_value=0)
accom_counts = accom_counts.reindex(columns=accom_codes, fill_value=0)

fig, ax = plt.subplots(figsize=(10, 5))
accom_counts.plot(
    kind="bar",
    ax=ax,
    color=["#E91E63", "#C2185B", "#F06292", "#FF9800"],
    edgecolor="white",
    width=0.7,
)
ax.set_xlabel("Dietary Need", fontsize=11)
ax.set_ylabel("Number of excerpts", fontsize=11)
ax.set_title("Accommodation-Related Codes by Dietary Need", fontsize=13, pad=12)
ax.set_xticklabels(accom_counts.index, rotation=20, ha="right", fontsize=10)
ax.legend(title="Code", fontsize=9)
ax.spines[["top", "right"]].set_visible(False)
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/05_accommodation_by_dietary_need.png", dpi=150, bbox_inches="tight")
plt.close()
print("Saved 05_accommodation_by_dietary_need.png")

print("\nAll charts saved to ../outputs/")
print(f"Total excerpts: {len(df)}")
print(f"Participants: {df['participant_id'].nunique()}")
print(f"Primary codes: {df['primary_code'].nunique()}")
print(f"Themes: {df['theme'].nunique()}")
