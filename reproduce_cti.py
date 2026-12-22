#!/usr/bin/env python3
"""Reproduce published CTI-sharing tables and Duy's secondary quotation analysis.

This script reconstructs published descriptive results from supplied workbooks.
It does NOT recreate the authors' unavailable interview transcripts or original
qualitative coding process. The 8 quotations / 16 retained codes are a secondary
analysis already documented in Thematic_Analysis.xlsx.
"""
from pathlib import Path
from collections import Counter
import json
import pandas as pd
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent
INP = BASE / "input"
OUT = BASE / "output"
OUT.mkdir(exist_ok=True)

TABLE1 = INP / "Table1_Reproduction.xlsx"
TABLE2 = INP / "Table2_Reproduction.xlsx"
TABLE3 = INP / "Table3_Reproduction.xlsx"
THEMATIC = INP / "Thematic_Analysis.xlsx"
COMPARISON = INP / "Overall_Comparison.xlsx"

checks = []
def check(name, observed, expected):
    ok = observed == expected
    checks.append({"check": name, "observed": observed, "expected": expected, "status": "PASS" if ok else "CHECK"})
    return ok

# 1) Published Table 1: seven selected literature entries
lit = pd.read_excel(TABLE1, sheet_name="Original_Table1")
lit.to_csv(OUT / "table1_original_reconstructed.csv", index=False, encoding="utf-8-sig")
check("Table 1 selected references", len(lit), 7)

# 2) Published Table 2: four expert groups, total 40
experts = pd.read_excel(TABLE2, sheet_name="Reproduced_Table2")
experts = experts[experts["Title"].notna() & experts["Title"].astype(str).str.strip().ne("Total")].copy()
experts["Percentage"] = experts["Number"] / experts["Number"].sum()
experts.to_csv(OUT / "table2_expert_distribution.csv", index=False, encoding="utf-8-sig")
check("Table 2 expert groups", len(experts), 4)
check("Table 2 total experts", int(experts["Number"].sum()), 40)

fig, ax = plt.subplots(figsize=(9, 5))
ax.barh(experts["Title"], experts["Number"])
ax.set_xlabel("Number of experts")
ax.set_title("Published distribution of 40 subject matter experts")
ax.invert_yaxis()
for i, v in enumerate(experts["Number"]):
    ax.text(v + 0.25, i, f"{int(v)} ({v/experts['Number'].sum():.1%})", va="center")
fig.tight_layout()
fig.savefig(OUT / "figure_table2_expert_distribution.png", dpi=200)
plt.close(fig)

# 3) Published Table 3: preserve the original list exactly; cleaned sheet is separate
questions = pd.read_excel(TABLE3, sheet_name="Original_Table3")
cleaned = pd.read_excel(TABLE3, sheet_name="Cleaned_Table3")
questions.to_csv(OUT / "table3_original_35_entries.csv", index=False, encoding="utf-8-sig")
cleaned.to_csv(OUT / "table3_supplementary_cleaned_version.csv", index=False, encoding="utf-8-sig")
check("Table 3 original listed entries", len(questions), 35)
check("Table 3 cleaned supplementary entries", len(cleaned), 34)

# 4) Secondary deductive coding of the eight quotations (not original interview dataset)
raw_quotes = pd.read_excel(THEMATIC, sheet_name="Raw_Quotes")
coding = pd.read_excel(THEMATIC, sheet_name="Coding")
codebook = pd.read_excel(THEMATIC, sheet_name="Codebook")
retained = coding[coding["Review Status"].astype(str).str.strip().eq("Retained")].copy()
excluded = coding[coding["Review Status"].astype(str).str.strip().eq("Excluded")].copy()
context = coding[coding["Review Status"].astype(str).str.strip().eq("Context Only")].copy()
counts = retained.groupby(["Code ID", "Code Name"], dropna=False).size().reset_index(name="Retained Frequency")
counts = codebook[["Code ID", "Code Name", "Theme", "Category"]].merge(counts, on=["Code ID", "Code Name"], how="left")
counts["Retained Frequency"] = counts["Retained Frequency"].fillna(0).astype(int)
counts["Percentage of retained assignments"] = counts["Retained Frequency"] / max(len(retained), 1)
counts.to_csv(OUT / "thematic_code_frequencies.csv", index=False, encoding="utf-8-sig")
retained.to_csv(OUT / "thematic_retained_coding_audit.csv", index=False, encoding="utf-8-sig")
check("Published quotations available for secondary analysis", len(raw_quotes), 8)
check("Retained secondary code assignments", len(retained), 16)
check("Excluded candidate assignments", len(excluded), 2)
check("Context-only quotations", len(context), 1)
check("Framework factors in codebook", len(codebook), 10)
check("Observed framework factors in retained codes", int((counts["Retained Frequency"] > 0).sum()), 9)

plot = counts.sort_values("Retained Frequency", ascending=True)
fig, ax = plt.subplots(figsize=(10, 6))
ax.barh(plot["Code Name"], plot["Retained Frequency"])
ax.set_xlabel("Retained code assignments")
ax.set_title("Secondary coding of eight published quotations (16 retained assignments)")
for i, v in enumerate(plot["Retained Frequency"]):
    ax.text(v + 0.04, i, str(int(v)), va="center")
ax.set_xlim(0, max(4, int(plot["Retained Frequency"].max()) + 1))
fig.tight_layout()
fig.savefig(OUT / "figure_thematic_code_frequency.png", dpi=200)
plt.close(fig)

# 5) Comparison summary: ten framework factors, 6 / 3 / 1
comparison = pd.read_excel(THEMATIC, sheet_name="Comparison")
summary = comparison[comparison["Comparison Status"].isin(["Consistent", "Partially Consistent", "Insufficient Evidence"])].copy()
status_counts = summary["Comparison Status"].value_counts().reindex(
    ["Consistent", "Partially Consistent", "Insufficient Evidence"], fill_value=0
)
check("Factors compared", len(summary), 10)
check("Consistent factors", int(status_counts["Consistent"]), 6)
check("Partially consistent factors", int(status_counts["Partially Consistent"]), 3)
check("Insufficient-evidence factors", int(status_counts["Insufficient Evidence"]), 1)
status_df = status_counts.rename_axis("Comparison Status").reset_index(name="Number of factors")
status_df["Percentage"] = status_df["Number of factors"] / len(summary)
status_df.to_csv(OUT / "framework_factor_comparison.csv", index=False, encoding="utf-8-sig")

fig, ax = plt.subplots(figsize=(8, 5))
ax.bar(status_df["Comparison Status"], status_df["Number of factors"])
ax.set_ylabel("Number of factors")
ax.set_title("Secondary evidence comparison across ten CTI factors")
ax.tick_params(axis="x", rotation=15)
for i, v in enumerate(status_df["Number of factors"]):
    ax.text(i, v + 0.08, f"{int(v)} ({v/len(summary):.0%})", ha="center")
ax.set_ylim(0, max(status_df["Number of factors"]) + 1.5)
fig.tight_layout()
fig.savefig(OUT / "figure_factor_comparison.png", dpi=200)
plt.close(fig)

# 6) Recreate the two published conceptual framework figures faithfully.
# Color is used only to distinguish groups; labels, hierarchy and flow follow the article.
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle

# Color-blind-friendly, restrained palette.
NAVY = "#24476B"
BLUE = "#DCEAF7"
TEAL = "#DDF1EC"
GOLD = "#FFF0CC"
PURPLE = "#EAE3F5"
INK = "#263442"
MUTED = "#64748B"
WHITE = "#FFFFFF"

# Figure 1 (original article, p. 3): three conceptual components only.
fig, ax = plt.subplots(figsize=(13, 6.4))
ax.set_xlim(0, 13)
ax.set_ylim(0, 6.4)
ax.axis("off")
ax.set_title("A Structured Approach for Evaluating CTI Sharing", fontsize=19,
             fontweight="bold", color=INK, pad=18)
# Outer frame as in the source figure.
ax.add_patch(Rectangle((0.35, 0.45), 12.3, 5.35, fill=False,
                       linewidth=1.7, edgecolor=INK))
blocks = [
    (0.72, 1.05, 2.25, 4.15, "Influences", BLUE,
     "Organization behaviors and\nprocesses that create the\nconditions for sharing\n\nLaws and regulations that\nshape organizations’\noperating environment"),
    (4.05, 1.55, 4.65, 3.65, "Enablers", TEAL,
     "Organizational behaviors, practices, and\ncapabilities that enable sharing"),
    (9.75, 1.25, 2.25, 3.95, "Practice", PURPLE,
     "CTI Sharing\noutcomes: what, who,\nhow, and when"),
]
for x, y, w, h, title, fill, body in blocks:
    patch = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.06",
                           facecolor=fill, edgecolor=NAVY, linewidth=1.8)
    ax.add_patch(patch)
    ax.text(x+w/2, y+h-0.38, title, ha="center", va="center",
            fontsize=15, fontweight="bold", color=NAVY)
    ax.text(x+w/2, y+h*0.48, body, ha="center", va="center",
            fontsize=11.5, color=INK, linespacing=1.35)
# Arrows between the three blocks, matching the source's left-to-right structure.
for x1, x2 in [(3.05, 3.92), (8.78, 9.62)]:
    ax.add_patch(FancyArrowPatch((x1, 3.12), (x2, 3.12), arrowstyle="simple",
                                 mutation_scale=22, facecolor="#CBD5E1",
                                 edgecolor=NAVY, linewidth=1.2))
ax.text(6.5, 0.17, "Figure 1. A structured approach for evaluating CTI Sharing outcomes.",
        ha="center", va="center", fontsize=9.5, color=MUTED)
fig.tight_layout()
fig.savefig(OUT / "figure1_conceptual_components_python.png", dpi=240, bbox_inches="tight", facecolor="white")
plt.close(fig)

# Figure 2 (original article, p. 8): four influences, six enablers in two
# subgroups (Willingness and Maturity), and three practice outcomes.
fig, ax = plt.subplots(figsize=(14, 8))
ax.set_xlim(0, 14)
ax.set_ylim(0, 8)
ax.axis("off")
ax.set_title("Factors Shaping CTI Sharing Outcomes", fontsize=20,
             fontweight="bold", color=INK, pad=18)
ax.add_patch(Rectangle((0.35, 0.45), 13.3, 6.95, fill=False,
                       linewidth=1.7, edgecolor=INK))

# Main group boxes.
main_groups = [
    (0.72, 1.05, 2.65, 5.75, "Influences", BLUE),
    (4.05, 1.05, 5.75, 5.75, "Enabler", TEAL),
    (10.48, 1.05, 2.65, 5.75, "Practice", PURPLE),
]
for x, y, w, h, title, fill in main_groups:
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.05",
                               facecolor=fill, edgecolor=NAVY, linewidth=1.8, alpha=0.72))
    ax.text(x+w/2, y+h-0.38, title, ha="center", va="center",
            fontsize=15, fontweight="bold", color=NAVY)

# Influences: four factors.
influences = ["Trust in People", "Trust in Technology", "Zero Trust",
              "Compliance Requirements\n& Challenges"]
for i, label in enumerate(influences):
    yy = 5.65 - i*1.12
    ax.add_patch(FancyBboxPatch((1.02, yy-0.34), 2.05, 0.72,
                               boxstyle="round,pad=0.04,rounding_size=0.04",
                               facecolor=WHITE, edgecolor=NAVY, linewidth=1.25))
    ax.text(2.045, yy, label, ha="center", va="center", fontsize=10.5, color=INK)

# Enabler subgroups with dashed boundaries as in the original.
subgroups = [
    (4.28, 1.55, 2.62, 4.72, "Willingness", GOLD,
     ["Actionability", "Reciprocity", "Retribution"]),
    (6.98, 1.55, 2.58, 4.72, "Maturity", TEAL,
     ["Tradecraft", "Platform", "Governance"]),
]
for x, y, w, h, title, fill, labels in subgroups:
    ax.add_patch(Rectangle((x, y), w, h, fill=True, facecolor=fill,
                           alpha=0.55, edgecolor=MUTED, linewidth=1.2,
                           linestyle="--"))
    ax.text(x+w/2, y+h-0.35, title, ha="center", va="center",
            fontsize=13, fontweight="bold", style="italic", color=NAVY)
    for i, label in enumerate(labels):
        yy = 5.15 - i*1.35
        ax.add_patch(Rectangle((x+0.25, yy-0.36), w-0.5, 0.72,
                               facecolor=WHITE, edgecolor=NAVY, linewidth=1.2))
        ax.text(x+w/2, yy, label, ha="center", va="center", fontsize=11, color=INK)

# Practice outcomes: three items.
practices = ["What gets\nshared", "Who shares", "How and when\nsharing happens"]
for i, label in enumerate(practices):
    yy = 5.55 - i*1.55
    ax.add_patch(Rectangle((10.82, yy-0.48), 1.97, 0.96,
                           facecolor=WHITE, edgecolor=NAVY, linewidth=1.25))
    ax.text(11.805, yy, label, ha="center", va="center", fontsize=10.8, color=INK)

# Main flow arrows only: Influences -> Enabler -> Practice.
for x1, x2 in [(3.45, 3.98), (9.88, 10.40)]:
    ax.add_patch(FancyArrowPatch((x1, 3.92), (x2, 3.92), arrowstyle="simple",
                                 mutation_scale=24, facecolor="#CBD5E1",
                                 edgecolor=NAVY, linewidth=1.2))
ax.text(7, 0.18, "Figure 2. A framework for exploring concepts in CTI Sharing.",
        ha="center", va="center", fontsize=9.5, color=MUTED)
fig.tight_layout()
fig.savefig(OUT / "figure2_ten_factor_framework_python.png", dpi=240, bbox_inches="tight", facecolor="white")
plt.close(fig)

# 7) Compact machine-readable run report
report = {
    "project": "CTI Sharing Research Reproduction",
    "source_article": "Abraham, Bélanger & Daultrey (2025), Journal of Cybersecurity, DOI: 10.1093/cybsec/tyaf016",
    "scope_note": "Published tables/framework reconstructed from supplied workbooks; thematic counts are secondary deductive coding of eight published quotations, not a recreation of the authors' original 40-interview analysis.",
    "key_results": {
        "table1_references": len(lit),
        "table2_experts": int(experts["Number"].sum()),
        "table2_groups": len(experts),
        "table3_original_entries": len(questions),
        "table3_cleaned_supplementary_entries": len(cleaned),
        "published_quotes_used_secondarily": len(raw_quotes),
        "retained_secondary_code_assignments": len(retained),
        "excluded_candidate_assignments": len(excluded),
        "context_only_quotes": len(context),
        "framework_factors": len(codebook),
        "factors_observed_in_quote_subset": int((counts["Retained Frequency"] > 0).sum()),
        "comparison_status": {k: int(v) for k, v in status_counts.items()},
    },
    "validation": checks,
    "overall_validation": "PASS" if all(x["status"] == "PASS" for x in checks) else "CHECK"
}
(OUT / "reproduction_run_report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

# 7) Human-readable summary
lines = [
    "CTI SHARING RESEARCH REPRODUCTION - RUN SUMMARY",
    "Source: Abraham, Belanger & Daultrey (2025), DOI 10.1093/cybsec/tyaf016",
    "",
    "PUBLISHED-RESULT RECONSTRUCTION",
    f"- Table 1 references: {len(lit)}",
    f"- Table 2: {int(experts['Number'].sum())} experts across {len(experts)} groups",
    f"- Table 3 original entries: {len(questions)} (cleaned supplementary copy: {len(cleaned)})",
    "",
    "SECONDARY ANALYSIS OF PUBLISHED QUOTATIONS (NOT ORIGINAL INTERVIEW DATA)",
    f"- Published quotations analyzed: {len(raw_quotes)}",
    f"- Retained code assignments: {len(retained)}",
    f"- Excluded candidate assignments: {len(excluded)}",
    f"- Context-only quotations: {len(context)}",
    f"- Framework factors observed in this quotation subset: {(counts['Retained Frequency'] > 0).sum()}/10",
    "",
    "COMPARISON OF TEN FRAMEWORK FACTORS",
    f"- Consistent: {int(status_counts['Consistent'])} ({status_counts['Consistent']/len(summary):.0%})",
    f"- Partially consistent: {int(status_counts['Partially Consistent'])} ({status_counts['Partially Consistent']/len(summary):.0%})",
    f"- Insufficient evidence: {int(status_counts['Insufficient Evidence'])} ({status_counts['Insufficient Evidence']/len(summary):.0%})",
    "",
    "VALIDATION",
] + [f"- {x['status']}: {x['check']} (observed={x['observed']}; expected={x['expected']})" for x in checks]
lines += ["", "Interpretation: successful reconstruction of published descriptive outputs does not mean the unavailable 40 interview transcripts or the authors' original coding were rerun."]
(OUT / "RUN_SUMMARY.txt").write_text("\n".join(lines), encoding="utf-8")

print("\n".join(lines))
print("\nGenerated files:")
for p in sorted(OUT.iterdir()):
    print(f"- {p.name} ({p.stat().st_size:,} bytes)")
