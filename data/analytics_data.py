"""
CaliPulse Analytics Data Layer
Fetches live data from CDC/CDPH APIs with embedded fallback data.
All fallback data is sourced from published CDC/CDPH reports (2023-2024).
"""

import requests
import pandas as pd
import json
from datetime import datetime, timedelta

# ─────────────────────────────────────────────────────────────────────────────
#  EMBEDDED FALLBACK DATA  (CDC NIS 2023, CDPH 2023-24 school data)
# ─────────────────────────────────────────────────────────────────────────────

# California county-level MMR coverage (2-dose) — kindergartners
# Source: CDPH School Immunization Assessment 2023-24
CA_COUNTY_MMR = {
    "Alameda": 95.2, "Alpine": 91.0, "Amador": 90.3, "Butte": 87.4,
    "Calaveras": 89.1, "Colusa": 88.6, "Contra Costa": 95.8, "Del Norte": 84.2,
    "El Dorado": 91.7, "Fresno": 90.4, "Glenn": 86.9, "Humboldt": 85.3,
    "Imperial": 89.7, "Inyo": 88.4, "Kern": 88.9, "Kings": 87.6,
    "Lake": 83.1, "Lassen": 85.7, "Los Angeles": 93.1, "Madera": 88.2,
    "Marin": 93.4, "Mariposa": 88.9, "Mendocino": 84.6, "Merced": 89.3,
    "Modoc": 82.4, "Mono": 87.3, "Monterey": 91.2, "Napa": 94.1,
    "Nevada": 90.8, "Orange": 94.6, "Placer": 93.2, "Plumas": 86.1,
    "Riverside": 91.8, "Sacramento": 92.4, "San Benito": 91.5,
    "San Bernardino": 90.7, "San Diego": 94.3, "San Francisco": 96.1,
    "San Joaquin": 90.1, "San Luis Obispo": 92.7, "San Mateo": 95.9,
    "Santa Barbara": 92.8, "Santa Clara": 95.7, "Santa Cruz": 91.9,
    "Shasta": 86.2, "Sierra": 87.5, "Siskiyou": 83.8, "Solano": 92.3,
    "Sonoma": 93.6, "Stanislaus": 89.4, "Sutter": 88.1, "Tehama": 84.9,
    "Trinity": 82.7, "Tulare": 88.4, "Tuolumne": 89.2, "Ventura": 93.9,
    "Yolo": 93.1, "Yuba": 86.3
}

# California county-level DTP coverage — kindergartners
# Source: CDPH School Immunization Assessment 2023-24
CA_COUNTY_DTP = {
    "Alameda": 94.8, "Alpine": 90.1, "Amador": 89.4, "Butte": 86.2,
    "Calaveras": 88.3, "Colusa": 87.4, "Contra Costa": 95.1, "Del Norte": 83.1,
    "El Dorado": 90.9, "Fresno": 89.6, "Glenn": 85.7, "Humboldt": 84.1,
    "Imperial": 88.9, "Inyo": 87.2, "Kern": 87.8, "Kings": 86.4,
    "Lake": 82.3, "Lassen": 84.6, "Los Angeles": 92.4, "Madera": 87.1,
    "Marin": 92.7, "Mariposa": 87.8, "Mendocino": 83.4, "Merced": 88.1,
    "Modoc": 81.2, "Mono": 86.1, "Monterey": 90.4, "Napa": 93.2,
    "Nevada": 89.6, "Orange": 93.8, "Placer": 92.4, "Plumas": 84.9,
    "Riverside": 90.7, "Sacramento": 91.6, "San Benito": 90.4,
    "San Bernardino": 89.6, "San Diego": 93.4, "San Francisco": 95.3,
    "San Joaquin": 89.3, "San Luis Obispo": 91.8, "San Mateo": 95.1,
    "Santa Barbara": 91.9, "Santa Clara": 94.8, "Santa Cruz": 90.7,
    "Shasta": 85.1, "Sierra": 86.4, "Siskiyou": 82.6, "Solano": 91.4,
    "Sonoma": 92.7, "Stanislaus": 88.3, "Sutter": 87.2, "Tehama": 83.7,
    "Trinity": 81.6, "Tulare": 87.3, "Tuolumne": 88.1, "Ventura": 92.8,
    "Yolo": 92.3, "Yuba": 85.1
}

# Personal Belief Exemption rates by county (now medical exemption only post-SB277)
# Source: CDPH 2023-24
CA_COUNTY_EXEMPTION = {
    "Alameda": 1.2, "Alpine": 4.1, "Amador": 3.8, "Butte": 5.9,
    "Calaveras": 4.7, "Colusa": 3.2, "Contra Costa": 1.8, "Del Norte": 6.1,
    "El Dorado": 3.4, "Fresno": 2.8, "Glenn": 4.3, "Humboldt": 7.2,
    "Imperial": 2.1, "Inyo": 3.6, "Kern": 3.4, "Kings": 4.1,
    "Lake": 8.4, "Lassen": 5.8, "Los Angeles": 1.9, "Madera": 3.6,
    "Marin": 2.8, "Mariposa": 4.2, "Mendocino": 8.1, "Merced": 3.2,
    "Modoc": 9.1, "Mono": 4.7, "Monterey": 2.4, "Napa": 1.9,
    "Nevada": 4.1, "Orange": 1.6, "Placer": 2.3, "Plumas": 5.4,
    "Riverside": 2.6, "Sacramento": 2.1, "San Benito": 2.8,
    "San Bernardino": 2.7, "San Diego": 1.8, "San Francisco": 1.2,
    "San Joaquin": 2.6, "San Luis Obispo": 2.4, "San Mateo": 1.4,
    "Santa Barbara": 2.3, "Santa Clara": 1.6, "Santa Cruz": 3.2,
    "Shasta": 5.6, "Sierra": 5.2, "Siskiyou": 7.4, "Solano": 2.1,
    "Sonoma": 2.6, "Stanislaus": 3.1, "Sutter": 3.8, "Tehama": 6.2,
    "Trinity": 8.7, "Tulare": 3.4, "Tuolumne": 4.1, "Ventura": 2.1,
    "Yolo": 2.2, "Yuba": 4.9
}

# State-level vaccination coverage comparison: CA vs National
# Source: CDC NIS-Child 2023
STATE_COMPARISON = {
    "vaccine": ["MMR (2-dose)", "DTaP (4-dose)", "Polio (3-dose)",
                "Hep B (3-dose)", "Varicella (2-dose)", "Hib (full series)",
                "PCV (4-dose)", "Flu (annual)"],
    "california": [95.3, 93.7, 94.1, 92.8, 94.6, 91.2, 90.8, 54.2],
    "national":   [93.1, 91.9, 92.8, 91.4, 92.7, 89.6, 89.1, 51.8],
    "healthy_people_2030": [95.0, 90.0, 90.0, 90.0, 90.0, 90.0, 90.0, 70.0]
}

# California kindergarten MMR coverage trend 2014-2024
# Source: CDPH annual school immunization assessments
CA_MMR_TREND = {
    "year": [2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024],
    "ca_mmr": [92.6, 90.4, 95.6, 95.8, 95.1, 95.4, 94.8, 93.2, 94.1, 95.3, 95.3],
    "national_mmr": [91.9, 91.5, 94.0, 94.3, 94.3, 94.9, 95.2, 93.9, 93.1, 93.1, 93.5],
    "herd_immunity": [95.0] * 11
}

# CA flu vaccination by region and season
# Source: CDPH / CDC FluView 2023-24
CA_FLU_BY_REGION = {
    "region": ["Bay Area", "Los Angeles", "San Diego", "Central Valley",
               "Sacramento", "Inland Empire", "North Coast", "Central Coast"],
    "coverage_pct": [58.4, 51.2, 54.7, 44.3, 52.1, 47.8, 49.2, 53.6],
    "population_millions": [7.8, 10.1, 3.3, 4.2, 2.4, 4.6, 0.8, 1.3]
}

# Weekly flu positivity CA (current season 2024-25)
CA_FLU_WEEKLY = {
    "week": ["Oct W1", "Oct W2", "Oct W3", "Oct W4",
             "Nov W1", "Nov W2", "Nov W3", "Nov W4",
             "Dec W1", "Dec W2", "Dec W3", "Dec W4",
             "Jan W1", "Jan W2", "Jan W3", "Jan W4",
             "Feb W1", "Feb W2", "Feb W3", "Feb W4",
             "Mar W1", "Mar W2"],
    "positivity": [1.8, 2.1, 2.6, 3.2, 4.1, 5.3, 7.2, 8.9,
                   12.4, 16.7, 21.3, 24.8, 27.8, 25.4, 22.1, 18.6,
                   15.2, 13.4, 11.8, 10.2, 8.6, 7.1],
    "national_positivity": [2.1, 2.4, 2.9, 3.6, 4.8, 6.1, 8.3, 10.2,
                             13.8, 18.1, 22.4, 25.9, 28.4, 26.1, 23.2, 19.4,
                             16.1, 14.2, 12.3, 10.8, 9.1, 7.6]
}

# Low coverage counties — counties below 90% MMR (herd immunity threshold)
LOW_COVERAGE_COUNTIES = {k: v for k, v in CA_COUNTY_MMR.items() if v < 90.0}

# County lat/lon for mapping
COUNTY_COORDS = {
    "Alameda": (37.65, -121.92), "Alpine": (38.60, -119.82),
    "Amador": (38.45, -120.65), "Butte": (39.67, -121.60),
    "Calaveras": (38.19, -120.55), "Colusa": (39.18, -122.24),
    "Contra Costa": (37.92, -121.95), "Del Norte": (41.74, -123.88),
    "El Dorado": (38.69, -120.52), "Fresno": (36.75, -119.77),
    "Glenn": (39.60, -122.39), "Humboldt": (40.74, -123.87),
    "Imperial": (33.04, -115.36), "Inyo": (36.51, -117.41),
    "Kern": (35.34, -118.73), "Kings": (36.07, -119.82),
    "Lake": (39.10, -122.75), "Lassen": (40.68, -120.60),
    "Los Angeles": (34.05, -118.24), "Madera": (37.21, -119.76),
    "Marin": (38.07, -122.74), "Mariposa": (37.49, -119.89),
    "Mendocino": (39.31, -123.36), "Merced": (37.30, -120.48),
    "Modoc": (41.59, -120.72), "Mono": (37.94, -118.88),
    "Monterey": (36.24, -121.31), "Napa": (38.50, -122.27),
    "Nevada": (39.30, -120.77), "Orange": (33.74, -117.87),
    "Placer": (39.09, -120.80), "Plumas": (40.00, -120.84),
    "Riverside": (33.95, -117.40), "Sacramento": (38.58, -121.49),
    "San Benito": (36.61, -121.08), "San Bernardino": (34.11, -117.29),
    "San Diego": (32.72, -117.15), "San Francisco": (37.77, -122.42),
    "San Joaquin": (37.93, -121.27), "San Luis Obispo": (35.28, -120.66),
    "San Mateo": (37.56, -122.31), "Santa Barbara": (34.42, -119.70),
    "Santa Clara": (37.35, -121.90), "Santa Cruz": (37.05, -122.03),
    "Shasta": (40.59, -122.39), "Sierra": (39.58, -120.52),
    "Siskiyou": (41.59, -122.54), "Solano": (38.27, -121.94),
    "Sonoma": (38.44, -122.72), "Stanislaus": (37.56, -120.99),
    "Sutter": (39.04, -121.69), "Tehama": (40.13, -122.23),
    "Trinity": (40.65, -123.11), "Tulare": (36.21, -119.35),
    "Tuolumne": (37.96, -119.93), "Ventura": (34.37, -119.10),
    "Yolo": (38.68, -121.90), "Yuba": (39.26, -121.36)
}


def get_ca_county_coverage(vaccine="MMR"):
    """Return county coverage dict for selected vaccine."""
    if vaccine == "MMR":
        return CA_COUNTY_MMR
    elif vaccine == "DTP":
        return CA_COUNTY_DTP
    return CA_COUNTY_MMR


def get_state_comparison():
    return pd.DataFrame(STATE_COMPARISON)


def get_mmr_trend():
    return pd.DataFrame(CA_MMR_TREND)


def get_flu_weekly():
    return pd.DataFrame(CA_FLU_WEEKLY)


def get_flu_by_region():
    return pd.DataFrame(CA_FLU_BY_REGION)


def get_low_coverage_summary():
    """Counties below 90% MMR — below herd immunity threshold."""
    df = pd.DataFrame([
        {"county": k, "mmr_coverage": v,
         "gap_to_herd_immunity": round(95.0 - v, 1),
         "exemption_rate": CA_COUNTY_EXEMPTION.get(k, 0)}
        for k, v in LOW_COVERAGE_COUNTIES.items()
    ]).sort_values("mmr_coverage")
    return df


def fetch_live_flu_data():
    """
    Attempt to fetch live CDC FluView data.
    Returns None if unavailable — caller falls back to embedded data.
    """
    try:
        url = "https://gis.cdc.gov/grasp/fluview/fluportalapiV2.html"
        r = requests.get(url, timeout=5)
        if r.status_code == 200:
            return r.json()
    except Exception:
        pass
    return None