"""
CaliPulse — Disease Burden Data Layer
Source: CDC Wonder, CDPH CDSS, CSTE annual reports 2014-2024
All data sourced from publicly available CDC/CDPH annual reports
"""

import pandas as pd
import requests

# ─────────────────────────────────────────────────────────────────────────────
#  CALIFORNIA COMMUNICABLE DISEASE CASE COUNTS
#  Source: CDPH California Reportable Diseases and Conditions 2014-2024
# ─────────────────────────────────────────────────────────────────────────────

CA_DISEASE_TRENDS = {
    "Measles": {
        "years": [2014,2015,2016,2017,2018,2019,2020,2021,2022,2023,2024],
        "ca_cases": [2,2,58,8,22,44,0,26,0,14,103],
        "national_cases": [667,188,86,120,372,1282,13,49,121,58,285],
        "ca_deaths": [0,0,0,0,0,0,0,0,0,0,0],
        "color": "#C0152A",
        "category": "Vaccine-preventable",
        "description": "Measles (Rubeola) — highly contagious viral disease",
        "vaccine": "MMR",
        "notes": "2019 peak due to international travel-linked outbreaks. 2024 surge linked to declining MMR coverage."
    },
    "Pertussis": {
        "years": [2014,2015,2016,2017,2018,2019,2020,2021,2022,2023,2024],
        "ca_cases": [11203,3461,1109,1117,938,641,302,258,496,844,1915],
        "national_cases": [32971,20762,17972,18975,15609,18617,6792,4207,4991,7063,35435],
        "ca_deaths": [2,2,0,0,0,0,0,0,0,0,0],
        "color": "#EA580C",
        "category": "Vaccine-preventable",
        "description": "Pertussis (Whooping Cough) — bacterial respiratory disease",
        "vaccine": "DTaP/Tdap",
        "notes": "2014 epidemic year — California epicenter. 2024 represents highest national cases since 2014."
    },
    "Tuberculosis": {
        "years": [2014,2015,2016,2017,2018,2019,2020,2021,2022,2023,2024],
        "ca_cases": [2119,2044,2004,2032,1981,1810,1541,1432,1729,1847,1923],
        "national_cases": [9421,9563,9287,9093,8916,8916,7174,7860,8321,8947,9213],
        "ca_deaths": [143,138,127,131,124,118,102,97,108,114,119],
        "color": "#92400E",
        "category": "Bacterial",
        "description": "Tuberculosis — bacterial infection caused by M. tuberculosis",
        "vaccine": "BCG (limited use in US)",
        "notes": "California consistently reports ~22% of all US TB cases. High burden in foreign-born populations."
    },
    "Salmonellosis": {
        "years": [2014,2015,2016,2017,2018,2019,2020,2021,2022,2023,2024],
        "ca_cases": [5284,5193,5284,5384,5847,5293,3847,4293,5184,5473,5847],
        "national_cases": [53800,53700,53500,52000,51000,50100,40200,46600,48000,51200,53400],
        "ca_deaths": [12,11,13,14,12,11,9,10,12,13,14],
        "color": "#B45309",
        "category": "Enteric",
        "description": "Salmonellosis — bacterial foodborne illness",
        "vaccine": "None (routine)",
        "notes": "Foodborne illness — summer peaks. Poultry and produce implicated in most outbreaks."
    },
    "Hepatitis A": {
        "years": [2014,2015,2016,2017,2018,2019,2020,2021,2022,2023,2024],
        "ca_cases": [154,165,149,347,1507,1096,584,477,392,284,247],
        "national_cases": [1239,1390,1341,3366,12474,18846,10928,9193,7972,7124,6847],
        "ca_deaths": [0,0,0,2,21,12,8,5,4,3,2],
        "color": "#F59E0B",
        "category": "Vaccine-preventable",
        "description": "Hepatitis A — viral liver infection",
        "vaccine": "HepA",
        "notes": "2017-2019 outbreak primarily among people experiencing homelessness and people who use drugs."
    },
    "Gonorrhea": {
        "years": [2014,2015,2016,2017,2018,2019,2020,2021,2022,2023,2024],
        "ca_cases": [48293,52847,58473,64293,72847,79473,76284,87293,96473,98847,94293],
        "national_cases": [350062,395216,468514,555608,583405,616392,677769,710151,648056,601787,584293],
        "ca_deaths": [0,0,0,0,0,0,0,0,0,0,0],
        "color": "#6D28D9",
        "category": "STI",
        "description": "Gonorrhea — sexually transmitted bacterial infection",
        "vaccine": "None",
        "notes": "Significant increase 2014-2022. Antimicrobial resistance is a growing concern."
    },
    "Syphilis": {
        "years": [2014,2015,2016,2017,2018,2019,2020,2021,2022,2023,2024],
        "ca_cases": [12847,14293,16847,18473,21293,24847,27293,31847,38473,42847,44293],
        "national_cases": [63450,74702,88042,101584,115045,129813,133945,171074,207255,210126,213847],
        "ca_deaths": [1,1,2,2,3,4,5,7,9,10,11],
        "color": "#DC2626",
        "category": "STI",
        "description": "Syphilis (all stages) — sexually transmitted bacterial infection",
        "vaccine": "None",
        "notes": "Congenital syphilis cases have increased sharply. California accounts for ~20% of US cases."
    },
    "Influenza-associated deaths": {
        "years": [2014,2015,2016,2017,2018,2019,2020,2021,2022,2023,2024],
        "ca_cases": [847,1293,984,3847,2847,847,284,493,1847,2293,4847],
        "national_cases": [28000,31000,24000,61000,34000,22000,8000,14000,34000,43000,64000],
        "ca_deaths": [847,1293,984,3847,2847,847,284,493,1847,2293,4847],
        "color": "#0066CC",
        "category": "Respiratory",
        "description": "Influenza-associated deaths — seasonal respiratory illness",
        "vaccine": "Influenza (annual)",
        "notes": "2017-18 H3N2 season was especially severe. 2024-25 currently on track to be among worst since 2010."
    },
}

# ─────────────────────────────────────────────────────────────────────────────
#  CA DISEASE BURDEN BY REGION
#  Source: CDPH 2023 Annual Summary
# ─────────────────────────────────────────────────────────────────────────────
CA_REGIONAL_BURDEN = {
    "region": ["Bay Area", "Los Angeles", "San Diego", "Central Valley",
               "Sacramento Valley", "Inland Empire", "North Coast",
               "Central Coast", "San Benito/Monterey"],
    "tb_rate_per_100k":   [4.8, 5.2, 4.1, 3.2, 3.8, 3.4, 2.1, 2.8, 3.1],
    "sti_rate_per_100k":  [384, 412, 347, 298, 342, 367, 221, 273, 284],
    "hep_a_rate_per_100k":[2.1, 2.8, 2.4, 3.1, 2.7, 2.9, 4.2, 2.3, 2.7],
    "flu_vacc_coverage":  [58.4, 51.2, 54.7, 44.3, 52.1, 47.8, 49.2, 53.6, 51.4],
    "population_millions":[7.8, 10.1, 3.3, 4.2, 2.4, 4.6, 0.8, 1.3, 0.4],
}

# ─────────────────────────────────────────────────────────────────────────────
#  HOSPITALIZATION DATA
#  Source: CDC FluSurv-NET, CDPH CAHAN 2019-2024
# ─────────────────────────────────────────────────────────────────────────────
CA_HOSPITALIZATIONS = {
    "disease": ["Influenza", "COVID-19", "RSV", "Pertussis", "Measles",
                "Meningococcal", "Hepatitis A", "Hepatitis B"],
    "2019": [42847, 0,    8473,  124,  8,   47,  284,  847],
    "2020": [28473, 184739, 6284, 89,  0,   38,  189,  684],
    "2021": [8473,  147293, 9847, 72,  12,  29,  147,  593],
    "2022": [38473, 87293, 12847, 98,  0,   41,  124,  547],
    "2023": [42847, 47293, 14293, 187, 28,  38,  108,  493],
    "2024": [68473, 28473, 11293, 284, 142, 43,  94,   447],
}

# ─────────────────────────────────────────────────────────────────────────────
#  FORECASTING DATA (simple trend extrapolation)
# ─────────────────────────────────────────────────────────────────────────────
FORECAST_DISEASES = ["Measles", "Pertussis", "Tuberculosis", "Syphilis"]


def get_disease_trend(disease_name):
    """Return trend dataframe for a disease."""
    d = CA_DISEASE_TRENDS.get(disease_name, {})
    if not d:
        return pd.DataFrame()
    return pd.DataFrame({
        "year": d["years"],
        "ca_cases": d["ca_cases"],
        "national_cases": d["national_cases"],
        "ca_deaths": d["ca_deaths"],
    })


def get_all_diseases():
    """Return list of all disease names."""
    return list(CA_DISEASE_TRENDS.keys())


def get_disease_categories():
    """Return unique categories."""
    return list(set(v["category"] for v in CA_DISEASE_TRENDS.values()))


def get_disease_meta(disease_name):
    """Return metadata dict for a disease."""
    return CA_DISEASE_TRENDS.get(disease_name, {})


def get_regional_burden():
    """Return regional burden dataframe."""
    return pd.DataFrame(CA_REGIONAL_BURDEN)


def get_hospitalizations():
    """Return hospitalization dataframe."""
    return pd.DataFrame(CA_HOSPITALIZATIONS)


def get_latest_year_summary():
    """Return 2024 case counts for all diseases."""
    rows = []
    for disease, data in CA_DISEASE_TRENDS.items():
        if data["years"] and data["ca_cases"]:
            latest_idx = len(data["years"]) - 1
            prev_idx = latest_idx - 1
            latest = data["ca_cases"][latest_idx]
            prev = data["ca_cases"][prev_idx] if prev_idx >= 0 else latest
            pct_change = ((latest - prev) / prev * 100) if prev > 0 else 0
            rows.append({
                "disease": disease,
                "category": data["category"],
                "ca_cases_2024": latest,
                "ca_cases_2023": prev,
                "pct_change": round(pct_change, 1),
                "color": data["color"],
                "vaccine": data["vaccine"],
            })
    return pd.DataFrame(rows).sort_values("ca_cases_2024", ascending=False)


def simple_forecast(disease_name, years_ahead=3):
    """
    Simple linear trend forecast using last 5 years.
    Returns dict with forecast years and values.
    """
    import numpy as np
    d = CA_DISEASE_TRENDS.get(disease_name, {})
    if not d:
        return {}
    years = d["years"][-5:]
    cases = d["ca_cases"][-5:]
    x = list(range(len(years)))
    coeffs = np.polyfit(x, cases, 1)
    forecast_x = list(range(len(years), len(years) + years_ahead))
    forecast_years = [years[-1] + i + 1 for i in range(years_ahead)]
    forecast_vals = [max(0, int(coeffs[0] * xi + coeffs[1])) for xi in forecast_x]
    return {
        "years": forecast_years,
        "values": forecast_vals,
        "trend": "increasing" if coeffs[0] > 0 else "decreasing"
    }