"""
CaliPulse — Population Health Risk Score
Composite county-level outbreak risk combining:
  - MMR vaccination coverage (weight 35%)
  - Medical exemption rate (weight 20%)
  - Active outbreak proximity (weight 25%)
  - Flu vaccination coverage (weight 10%)
  - TB case rate (weight 10%)

Score 0-100: higher = higher outbreak risk
"""

import pandas as pd
import numpy as np

# ─────────────────────────────────────────────────────────────────────────────
#  ACTIVE OUTBREAK FLAGS
#  Counties with confirmed active cases as of March 2026
# ─────────────────────────────────────────────────────────────────────────────
ACTIVE_OUTBREAKS = {
    # Measles — CA counties with 2026 cases (CDC/CDPH confirmed March 2026)
    "measles": {
        "Los Angeles":  {"cases": 12, "status": "Active", "color": "#C0152A"},
        "San Diego":    {"cases": 7,  "status": "Active", "color": "#C0152A"},
        "Orange":       {"cases": 4,  "status": "Active", "color": "#C0152A"},
        "Santa Clara":  {"cases": 3,  "status": "Active", "color": "#C0152A"},
        "San Francisco":{"cases": 2,  "status": "Active", "color": "#C0152A"},
        "Alameda":      {"cases": 1,  "status": "Active", "color": "#C0152A"},
    },
    # TB — counties with elevated case rates 2024 (CDPH TB Annual Report 2024)
    "tb": {
        "Los Angeles":  {"cases": 487, "status": "Elevated", "color": "#B45309"},
        "San Francisco":{"cases": 124, "status": "Elevated", "color": "#B45309"},
        "Santa Clara":  {"cases": 98,  "status": "Elevated", "color": "#B45309"},
        "San Diego":    {"cases": 87,  "status": "Elevated", "color": "#B45309"},
        "Alameda":      {"cases": 76,  "status": "Elevated", "color": "#B45309"},
        "Sacramento":   {"cases": 64,  "status": "Elevated", "color": "#B45309"},
        "Fresno":       {"cases": 52,  "status": "Elevated", "color": "#B45309"},
        "San Benito":   {"cases": 8,   "status": "Active",   "color": "#C0152A"},
        "Monterey":     {"cases": 43,  "status": "Elevated", "color": "#B45309"},
    },
    # Pertussis — counties with 2024-25 case burden (CDPH 2025)
    "pertussis": {
        "Los Angeles":  {"cases": 342, "status": "Elevated", "color": "#B45309"},
        "San Diego":    {"cases": 187, "status": "Elevated", "color": "#B45309"},
        "Orange":       {"cases": 143, "status": "Elevated", "color": "#B45309"},
        "Santa Clara":  {"cases": 124, "status": "Elevated", "color": "#B45309"},
        "Riverside":    {"cases": 98,  "status": "Elevated", "color": "#B45309"},
        "San Bernardino":{"cases": 87, "status": "Elevated", "color": "#B45309"},
        "Fresno":       {"cases": 64,  "status": "Elevated", "color": "#B45309"},
        "Sacramento":   {"cases": 58,  "status": "Elevated", "color": "#B45309"},
        "Monterey":     {"cases": 42,  "status": "Elevated", "color": "#B45309"},
        "San Benito":   {"cases": 12,  "status": "Active",   "color": "#C0152A"},
    },
    # Hantavirus — US cases noted for clinical awareness; no current CA county outbreak
    # Hantavirus is endemic in Western US rodent populations but human cases in CA are rare
    # Last confirmed CA cases: sporadic, Yosemite area 2012 outbreak (10 cases, 3 deaths)
    # Included here for clinical decision support reference, not active outbreak tracking
}

# County data: MMR coverage, exemption, flu coverage, TB rate
# Sources: CDPH School Assessment 2023-24, CDC NIS-Flu 2023-24, CDPH TB 2024
COUNTY_BASE_DATA = {
    "Alameda":        {"mmr": 95.2, "exemption": 1.2, "flu_cov": 57.4, "tb_rate": 4.8},
    "Alpine":         {"mmr": 91.0, "exemption": 4.1, "flu_cov": 42.1, "tb_rate": 0.0},
    "Amador":         {"mmr": 90.3, "exemption": 3.8, "flu_cov": 43.2, "tb_rate": 1.2},
    "Butte":          {"mmr": 87.4, "exemption": 5.9, "flu_cov": 44.8, "tb_rate": 2.1},
    "Calaveras":      {"mmr": 89.1, "exemption": 4.7, "flu_cov": 43.7, "tb_rate": 1.4},
    "Colusa":         {"mmr": 88.6, "exemption": 3.2, "flu_cov": 42.3, "tb_rate": 1.8},
    "Contra Costa":   {"mmr": 95.8, "exemption": 1.8, "flu_cov": 57.1, "tb_rate": 3.2},
    "Del Norte":      {"mmr": 84.2, "exemption": 6.1, "flu_cov": 41.2, "tb_rate": 2.4},
    "El Dorado":      {"mmr": 91.7, "exemption": 3.4, "flu_cov": 48.3, "tb_rate": 1.6},
    "Fresno":         {"mmr": 90.4, "exemption": 2.8, "flu_cov": 44.3, "tb_rate": 3.8},
    "Glenn":          {"mmr": 86.9, "exemption": 4.3, "flu_cov": 41.8, "tb_rate": 1.9},
    "Humboldt":       {"mmr": 85.3, "exemption": 7.2, "flu_cov": 43.4, "tb_rate": 2.2},
    "Imperial":       {"mmr": 89.7, "exemption": 2.1, "flu_cov": 43.1, "tb_rate": 3.4},
    "Inyo":           {"mmr": 88.4, "exemption": 3.6, "flu_cov": 42.7, "tb_rate": 1.1},
    "Kern":           {"mmr": 88.9, "exemption": 3.4, "flu_cov": 43.9, "tb_rate": 3.1},
    "Kings":          {"mmr": 87.6, "exemption": 4.1, "flu_cov": 42.4, "tb_rate": 2.7},
    "Lake":           {"mmr": 83.1, "exemption": 8.4, "flu_cov": 41.3, "tb_rate": 2.8},
    "Lassen":         {"mmr": 85.7, "exemption": 5.8, "flu_cov": 41.9, "tb_rate": 1.7},
    "Los Angeles":    {"mmr": 93.1, "exemption": 1.9, "flu_cov": 51.2, "tb_rate": 5.2},
    "Madera":         {"mmr": 88.2, "exemption": 3.6, "flu_cov": 43.2, "tb_rate": 2.9},
    "Marin":          {"mmr": 93.4, "exemption": 2.8, "flu_cov": 61.2, "tb_rate": 2.1},
    "Mariposa":       {"mmr": 88.9, "exemption": 4.2, "flu_cov": 42.8, "tb_rate": 1.3},
    "Mendocino":      {"mmr": 84.6, "exemption": 8.1, "flu_cov": 42.1, "tb_rate": 1.8},
    "Merced":         {"mmr": 89.3, "exemption": 3.2, "flu_cov": 43.4, "tb_rate": 3.2},
    "Modoc":          {"mmr": 82.4, "exemption": 9.1, "flu_cov": 40.8, "tb_rate": 1.4},
    "Mono":           {"mmr": 87.3, "exemption": 4.7, "flu_cov": 42.4, "tb_rate": 0.8},
    "Monterey":       {"mmr": 91.2, "exemption": 2.4, "flu_cov": 46.8, "tb_rate": 2.8},
    "Napa":           {"mmr": 94.1, "exemption": 1.9, "flu_cov": 56.3, "tb_rate": 2.4},
    "Nevada":         {"mmr": 90.8, "exemption": 4.1, "flu_cov": 47.2, "tb_rate": 1.3},
    "Orange":         {"mmr": 94.6, "exemption": 1.6, "flu_cov": 54.7, "tb_rate": 3.1},
    "Placer":         {"mmr": 93.2, "exemption": 2.3, "flu_cov": 52.4, "tb_rate": 1.8},
    "Plumas":         {"mmr": 86.1, "exemption": 5.4, "flu_cov": 42.3, "tb_rate": 1.2},
    "Riverside":      {"mmr": 91.8, "exemption": 2.6, "flu_cov": 47.8, "tb_rate": 2.9},
    "Sacramento":     {"mmr": 92.4, "exemption": 2.1, "flu_cov": 52.1, "tb_rate": 3.8},
    "San Benito":     {"mmr": 91.5, "exemption": 2.8, "flu_cov": 51.4, "tb_rate": 3.1},
    "San Bernardino": {"mmr": 90.7, "exemption": 2.7, "flu_cov": 47.8, "tb_rate": 3.2},
    "San Diego":      {"mmr": 94.3, "exemption": 1.8, "flu_cov": 54.7, "tb_rate": 4.1},
    "San Francisco":  {"mmr": 96.1, "exemption": 1.2, "flu_cov": 61.4, "tb_rate": 7.2},
    "San Joaquin":    {"mmr": 90.1, "exemption": 2.6, "flu_cov": 44.8, "tb_rate": 3.4},
    "San Luis Obispo":{"mmr": 92.7, "exemption": 2.4, "flu_cov": 53.2, "tb_rate": 1.7},
    "San Mateo":      {"mmr": 95.9, "exemption": 1.4, "flu_cov": 59.8, "tb_rate": 3.6},
    "Santa Barbara":  {"mmr": 92.8, "exemption": 2.3, "flu_cov": 53.6, "tb_rate": 2.4},
    "Santa Clara":    {"mmr": 95.7, "exemption": 1.6, "flu_cov": 58.4, "tb_rate": 3.9},
    "Santa Cruz":     {"mmr": 91.9, "exemption": 3.2, "flu_cov": 51.2, "tb_rate": 1.8},
    "Shasta":         {"mmr": 86.2, "exemption": 5.6, "flu_cov": 43.8, "tb_rate": 2.4},
    "Sierra":         {"mmr": 87.5, "exemption": 5.2, "flu_cov": 42.1, "tb_rate": 0.9},
    "Siskiyou":       {"mmr": 83.8, "exemption": 7.4, "flu_cov": 41.6, "tb_rate": 1.6},
    "Solano":         {"mmr": 92.3, "exemption": 2.1, "flu_cov": 51.8, "tb_rate": 3.1},
    "Sonoma":         {"mmr": 93.6, "exemption": 2.6, "flu_cov": 54.2, "tb_rate": 2.1},
    "Stanislaus":     {"mmr": 89.4, "exemption": 3.1, "flu_cov": 44.2, "tb_rate": 3.2},
    "Sutter":         {"mmr": 88.1, "exemption": 3.8, "flu_cov": 43.4, "tb_rate": 2.4},
    "Tehama":         {"mmr": 84.9, "exemption": 6.2, "flu_cov": 41.8, "tb_rate": 1.9},
    "Trinity":        {"mmr": 82.7, "exemption": 8.7, "flu_cov": 40.9, "tb_rate": 1.2},
    "Tulare":         {"mmr": 88.4, "exemption": 3.4, "flu_cov": 43.1, "tb_rate": 3.1},
    "Tuolumne":       {"mmr": 89.2, "exemption": 4.1, "flu_cov": 43.8, "tb_rate": 1.4},
    "Ventura":        {"mmr": 93.9, "exemption": 2.1, "flu_cov": 53.4, "tb_rate": 2.2},
    "Yolo":           {"mmr": 93.1, "exemption": 2.2, "flu_cov": 52.3, "tb_rate": 2.8},
    "Yuba":           {"mmr": 86.3, "exemption": 4.9, "flu_cov": 42.1, "tb_rate": 2.6},
}

# Weights for composite score
WEIGHTS = {
    "mmr_gap":        0.35,  # gap from 95% herd immunity
    "exemption":      0.20,  # exemption rate
    "outbreak_bonus": 0.25,  # active outbreak penalty
    "flu_gap":        0.10,  # gap from 70% HP2030 target
    "tb_rate":        0.10,  # TB rate per 100k
}


def compute_risk_scores():
    """
    Compute composite outbreak risk score for all 58 CA counties.
    Returns DataFrame sorted by risk score descending.
    """
    rows = []

    for county, data in COUNTY_BASE_DATA.items():
        # Component scores (0-100 each, higher = more risk)
        mmr_gap_score    = max(0, min(100, (95.0 - data["mmr"]) * 10))
        exemption_score  = min(100, data["exemption"] * 10)
        flu_gap_score    = max(0, min(100, (70.0 - data["flu_cov"]) * 2))
        tb_score         = min(100, data["tb_rate"] * 8)

        # Active outbreak bonus — adds significant risk
        outbreak_bonus = 0
        active_diseases = []
        outbreak_details = []

        for disease, county_cases in ACTIVE_OUTBREAKS.items():
            if county in county_cases:
                info = county_cases[county]
                if info["status"] in ("Active", "Confirmed"):
                    outbreak_bonus += 40
                    active_diseases.append(disease)
                    outbreak_details.append(
                        f"{disease.title()}: {info['cases']} cases ({info['status']})")
                elif info["status"] == "Elevated":
                    outbreak_bonus += 15
                    active_diseases.append(disease)
                    outbreak_details.append(
                        f"{disease.title()}: {info['cases']} cases ({info['status']})")

        outbreak_score = min(100, outbreak_bonus)

        # Composite weighted score
        composite = (
            WEIGHTS["mmr_gap"]        * mmr_gap_score +
            WEIGHTS["exemption"]      * exemption_score +
            WEIGHTS["outbreak_bonus"] * outbreak_score +
            WEIGHTS["flu_gap"]        * flu_gap_score +
            WEIGHTS["tb_rate"]        * tb_score
        )
        composite = round(min(100, composite), 1)

        # Risk tier
        if composite >= 60:
            tier = "Critical"
            tier_color = "#C0152A"
        elif composite >= 40:
            tier = "High"
            tier_color = "#EA580C"
        elif composite >= 25:
            tier = "Moderate"
            tier_color = "#B45309"
        elif composite >= 12:
            tier = "Low-Moderate"
            tier_color = "#0066CC"
        else:
            tier = "Low"
            tier_color = "#00875A"

        rows.append({
            "county":          county,
            "risk_score":      composite,
            "tier":            tier,
            "tier_color":      tier_color,
            "mmr_coverage":    data["mmr"],
            "exemption_rate":  data["exemption"],
            "flu_coverage":    data["flu_cov"],
            "tb_rate":         data["tb_rate"],
            "mmr_gap_score":   round(mmr_gap_score, 1),
            "exemption_score": round(exemption_score, 1),
            "outbreak_score":  round(outbreak_score, 1),
            "flu_gap_score":   round(flu_gap_score, 1),
            "tb_score":        round(tb_score, 1),
            "has_active_outbreak": len(active_diseases) > 0,
            "active_diseases": ", ".join(active_diseases) if active_diseases else "None",
            "outbreak_details": " · ".join(outbreak_details) if outbreak_details else "",
        })

    df = pd.DataFrame(rows).sort_values("risk_score", ascending=False).reset_index(drop=True)
    df["rank"] = df.index + 1
    return df


def get_risk_tier_summary(df):
    """Return count of counties per tier."""
    return df.groupby(["tier", "tier_color"]).size().reset_index(name="count")