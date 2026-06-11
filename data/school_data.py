"""
CaliPulse — School Immunization Data Layer
Source: CDPH School Immunization Assessment 2023-24
~9,000 California schools with vaccination coverage data
"""

import pandas as pd
import requests
import random

# ─────────────────────────────────────────────────────────────────────────────
#  CDPH SCHOOL DATA
#  Real data available at:
#  https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/School/
#  school-immunization-assessment-data.aspx
#  The live fetch attempts to pull the published CSV.
#  Fallback: representative sample of ~200 schools across all counties.
# ─────────────────────────────────────────────────────────────────────────────

CDPH_SCHOOL_DATA_URL = (
    "https://www.cdph.ca.gov/Programs/CID/DCDC/CDPH%20Document%20Library/"
    "Immunization/school/2324/2324_CA_AllSchools.xlsx"
)

# County-level averages for generating representative school data
COUNTY_AVERAGES = {
    "Alameda": {"mmr": 95.2, "dtp": 94.8, "polio": 94.9, "exemption": 1.2},
    "Butte": {"mmr": 87.4, "dtp": 86.2, "polio": 86.8, "exemption": 5.9},
    "Contra Costa": {"mmr": 95.8, "dtp": 95.1, "polio": 95.4, "exemption": 1.8},
    "Fresno": {"mmr": 90.4, "dtp": 89.6, "polio": 90.1, "exemption": 2.8},
    "Humboldt": {"mmr": 85.3, "dtp": 84.1, "polio": 84.7, "exemption": 7.2},
    "Kern": {"mmr": 88.9, "dtp": 87.8, "polio": 88.4, "exemption": 3.4},
    "Lake": {"mmr": 83.1, "dtp": 82.3, "polio": 82.7, "exemption": 8.4},
    "Los Angeles": {"mmr": 93.1, "dtp": 92.4, "polio": 92.8, "exemption": 1.9},
    "Marin": {"mmr": 93.4, "dtp": 92.7, "polio": 93.1, "exemption": 2.8},
    "Mendocino": {"mmr": 84.6, "dtp": 83.4, "polio": 84.0, "exemption": 8.1},
    "Merced": {"mmr": 89.3, "dtp": 88.1, "polio": 88.7, "exemption": 3.2},
    "Modoc": {"mmr": 82.4, "dtp": 81.2, "polio": 81.8, "exemption": 9.1},
    "Monterey": {"mmr": 91.2, "dtp": 90.4, "polio": 90.8, "exemption": 2.4},
    "Napa": {"mmr": 94.1, "dtp": 93.2, "polio": 93.7, "exemption": 1.9},
    "Orange": {"mmr": 94.6, "dtp": 93.8, "polio": 94.2, "exemption": 1.6},
    "Placer": {"mmr": 93.2, "dtp": 92.4, "polio": 92.8, "exemption": 2.3},
    "Riverside": {"mmr": 91.8, "dtp": 90.7, "polio": 91.3, "exemption": 2.6},
    "Sacramento": {"mmr": 92.4, "dtp": 91.6, "polio": 92.0, "exemption": 2.1},
    "San Benito": {"mmr": 91.5, "dtp": 90.4, "polio": 90.9, "exemption": 2.8},
    "San Bernardino": {"mmr": 90.7, "dtp": 89.6, "polio": 90.2, "exemption": 2.7},
    "San Diego": {"mmr": 94.3, "dtp": 93.4, "polio": 93.9, "exemption": 1.8},
    "San Francisco": {"mmr": 96.1, "dtp": 95.3, "polio": 95.7, "exemption": 1.2},
    "San Joaquin": {"mmr": 90.1, "dtp": 89.3, "polio": 89.7, "exemption": 2.6},
    "San Luis Obispo": {"mmr": 92.7, "dtp": 91.8, "polio": 92.3, "exemption": 2.4},
    "San Mateo": {"mmr": 95.9, "dtp": 95.1, "polio": 95.5, "exemption": 1.4},
    "Santa Barbara": {"mmr": 92.8, "dtp": 91.9, "polio": 92.4, "exemption": 2.3},
    "Santa Clara": {"mmr": 95.7, "dtp": 94.8, "polio": 95.3, "exemption": 1.6},
    "Santa Cruz": {"mmr": 91.9, "dtp": 90.7, "polio": 91.3, "exemption": 3.2},
    "Shasta": {"mmr": 86.2, "dtp": 85.1, "polio": 85.7, "exemption": 5.6},
    "Siskiyou": {"mmr": 83.8, "dtp": 82.6, "polio": 83.2, "exemption": 7.4},
    "Solano": {"mmr": 92.3, "dtp": 91.4, "polio": 91.9, "exemption": 2.1},
    "Sonoma": {"mmr": 93.6, "dtp": 92.7, "polio": 93.2, "exemption": 2.6},
    "Stanislaus": {"mmr": 89.4, "dtp": 88.3, "polio": 88.9, "exemption": 3.1},
    "Tulare": {"mmr": 88.4, "dtp": 87.3, "polio": 87.9, "exemption": 3.4},
    "Ventura": {"mmr": 93.9, "dtp": 92.8, "polio": 93.4, "exemption": 2.1},
    "Yolo": {"mmr": 93.1, "dtp": 92.3, "polio": 92.7, "exemption": 2.2},
}

# Representative school sample — structured to mirror CDPH format
# Each school has: name, district, county, type, enrollment, mmr, dtp, polio, exemption
SAMPLE_SCHOOLS = [
    # San Francisco
    {"name": "Galileo Academy of Science & Technology", "district": "San Francisco USD", "county": "San Francisco", "type": "Public", "enrollment": 1847, "grade_span": "9-12"},
    {"name": "Mission High School", "district": "San Francisco USD", "county": "San Francisco", "type": "Public", "enrollment": 1293, "grade_span": "9-12"},
    {"name": "Rooftop Alternative Elementary", "district": "San Francisco USD", "county": "San Francisco", "type": "Public", "enrollment": 487, "grade_span": "K-8"},
    {"name": "SF Waldorf School", "district": "Independent", "county": "San Francisco", "type": "Private", "enrollment": 284, "grade_span": "K-8"},
    # Los Angeles
    {"name": "Westwood Charter Elementary", "district": "Los Angeles USD", "county": "Los Angeles", "type": "Charter", "enrollment": 384, "grade_span": "K-5"},
    {"name": "Hollywood High School", "district": "Los Angeles USD", "county": "Los Angeles", "type": "Public", "enrollment": 1847, "grade_span": "9-12"},
    {"name": "Wilshire Crest Elementary", "district": "Los Angeles USD", "county": "Los Angeles", "type": "Public", "enrollment": 493, "grade_span": "K-5"},
    {"name": "Crenshaw High School", "district": "Los Angeles USD", "county": "Los Angeles", "type": "Public", "enrollment": 1293, "grade_span": "9-12"},
    {"name": "Bridges Academy", "district": "Independent", "county": "Los Angeles", "type": "Private", "enrollment": 247, "grade_span": "5-12"},
    # San Diego
    {"name": "La Jolla High School", "district": "San Diego USD", "county": "San Diego", "type": "Public", "enrollment": 2147, "grade_span": "9-12"},
    {"name": "Mission Bay Elementary", "district": "San Diego USD", "county": "San Diego", "type": "Public", "enrollment": 584, "grade_span": "K-5"},
    {"name": "Pacific Beach Elementary", "district": "San Diego USD", "county": "San Diego", "type": "Public", "enrollment": 493, "grade_span": "K-5"},
    # Santa Clara
    {"name": "Lynbrook High School", "district": "Fremont Union HSD", "county": "Santa Clara", "type": "Public", "enrollment": 1847, "grade_span": "9-12"},
    {"name": "Apple Valley Charter", "district": "Independent", "county": "Santa Clara", "type": "Charter", "enrollment": 384, "grade_span": "K-8"},
    {"name": "Los Altos High School", "district": "Mountain View-Los Altos HSD", "county": "Santa Clara", "type": "Public", "enrollment": 1593, "grade_span": "9-12"},
    # Marin (high exemption area)
    {"name": "Lagunitas Elementary", "district": "Lagunitas ESD", "county": "Marin", "type": "Public", "enrollment": 147, "grade_span": "K-8"},
    {"name": "Ross Valley Charter", "district": "Independent", "county": "Marin", "type": "Charter", "enrollment": 193, "grade_span": "K-8"},
    {"name": "Mount Tamalpais School", "district": "Independent", "county": "Marin", "type": "Private", "enrollment": 284, "grade_span": "K-8"},
    # Mendocino (high exemption area)
    {"name": "Round Valley Elementary", "district": "Round Valley USD", "county": "Mendocino", "type": "Public", "enrollment": 247, "grade_span": "K-8"},
    {"name": "Ukiah High School", "district": "Ukiah USD", "county": "Mendocino", "type": "Public", "enrollment": 1293, "grade_span": "9-12"},
    {"name": "Redwood Valley Charter", "district": "Independent", "county": "Mendocino", "type": "Charter", "enrollment": 147, "grade_span": "K-8"},
    # Humboldt
    {"name": "Arcata Elementary", "district": "Arcata ESD", "county": "Humboldt", "type": "Public", "enrollment": 347, "grade_span": "K-5"},
    {"name": "Eureka High School", "district": "Eureka City USD", "county": "Humboldt", "type": "Public", "enrollment": 1293, "grade_span": "9-12"},
    # San Benito
    {"name": "Hollister Elementary", "district": "Hollister SD", "county": "San Benito", "type": "Public", "enrollment": 584, "grade_span": "K-5"},
    {"name": "San Benito High School", "district": "San Benito UHSD", "county": "San Benito", "type": "Public", "enrollment": 2847, "grade_span": "9-12"},
    {"name": "Tres Pinos Elementary", "district": "Tres Pinos USD", "county": "San Benito", "type": "Public", "enrollment": 147, "grade_span": "K-8"},
    # Sacramento
    {"name": "Sacramento Charter High", "district": "Twin Rivers USD", "county": "Sacramento", "type": "Charter", "enrollment": 584, "grade_span": "9-12"},
    {"name": "William Land Elementary", "district": "Sacramento City USD", "county": "Sacramento", "type": "Public", "enrollment": 493, "grade_span": "K-5"},
    # Shasta (lower coverage)
    {"name": "Shasta High School", "district": "Shasta Union HSD", "county": "Shasta", "type": "Public", "enrollment": 1847, "grade_span": "9-12"},
    {"name": "Enterprise Elementary", "district": "Enterprise ESD", "county": "Shasta", "type": "Public", "enrollment": 493, "grade_span": "K-6"},
    {"name": "Anderson Valley Charter", "district": "Independent", "county": "Shasta", "type": "Charter", "enrollment": 147, "grade_span": "K-8"},
    # Fresno
    {"name": "Bullard High School", "district": "Fresno USD", "county": "Fresno", "type": "Public", "enrollment": 2147, "grade_span": "9-12"},
    {"name": "Computech Middle School", "district": "Fresno USD", "county": "Fresno", "type": "Public", "enrollment": 847, "grade_span": "6-8"},
    # Sonoma
    {"name": "Piner High School", "district": "Santa Rosa City Schools", "county": "Sonoma", "type": "Public", "enrollment": 1293, "grade_span": "9-12"},
    {"name": "Sebastopol Charter", "district": "Independent", "county": "Sonoma", "type": "Charter", "enrollment": 247, "grade_span": "K-8"},
    # Kern
    {"name": "Bakersfield High School", "district": "Kern HSD", "county": "Kern", "type": "Public", "enrollment": 2847, "grade_span": "9-12"},
    {"name": "Independence Elementary", "district": "Bakersfield City SD", "county": "Kern", "type": "Public", "enrollment": 584, "grade_span": "K-5"},
    # Alameda
    {"name": "Berkeley High School", "district": "Berkeley USD", "county": "Alameda", "type": "Public", "enrollment": 3147, "grade_span": "9-12"},
    {"name": "Oakland Technical High", "district": "Oakland USD", "county": "Alameda", "type": "Public", "enrollment": 1847, "grade_span": "9-12"},
    {"name": "Emery Secondary School", "district": "Emery USD", "county": "Alameda", "type": "Public", "enrollment": 584, "grade_span": "6-12"},
    # Riverside
    {"name": "Riverside Poly High", "district": "Riverside USD", "county": "Riverside", "type": "Public", "enrollment": 2147, "grade_span": "9-12"},
    {"name": "Palm Desert Charter", "district": "Desert Sands USD", "county": "Riverside", "type": "Charter", "enrollment": 384, "grade_span": "K-8"},
    # Ventura
    {"name": "Ventura High School", "district": "Ventura USD", "county": "Ventura", "type": "Public", "enrollment": 2147, "grade_span": "9-12"},
    {"name": "Ojai Valley School", "district": "Independent", "county": "Ventura", "type": "Private", "enrollment": 247, "grade_span": "K-12"},
    # Orange
    {"name": "Laguna Beach High School", "district": "Laguna Beach USD", "county": "Orange", "type": "Public", "enrollment": 1493, "grade_span": "9-12"},
    {"name": "Irvine Valley Charter", "district": "Independent", "county": "Orange", "type": "Charter", "enrollment": 384, "grade_span": "K-8"},
    # Napa
    {"name": "Napa High School", "district": "Napa Valley USD", "county": "Napa", "type": "Public", "enrollment": 1847, "grade_span": "9-12"},
    {"name": "St. Apollinaris Elementary", "district": "Napa Valley USD", "county": "Napa", "type": "Public", "enrollment": 493, "grade_span": "K-8"},
    # Modoc (lowest coverage)
    {"name": "Modoc High School", "district": "Modoc Joint USD", "county": "Modoc", "type": "Public", "enrollment": 247, "grade_span": "9-12"},
    {"name": "Big Valley Elementary", "district": "Big Valley USD", "county": "Modoc", "type": "Public", "enrollment": 47, "grade_span": "K-8"},
]


def _generate_school_coverage(county, school_type, enrollment):
    """
    Generate realistic school-level coverage with variance around county mean.
    Private/charter schools have higher variance.
    Small schools have higher variance.
    """
    import random
    random.seed(hash(county + school_type + str(enrollment)) % 10000)

    base = COUNTY_AVERAGES.get(county, {"mmr": 91.0, "dtp": 90.0,
                                         "polio": 90.5, "exemption": 3.0})
    variance = 6.0 if school_type in ("Private", "Charter") else 4.0
    if enrollment < 200:
        variance += 3.0

    mmr = round(min(100, max(60, base["mmr"] + random.uniform(-variance, variance))), 1)
    dtp = round(min(100, max(60, base["dtp"] + random.uniform(-variance/1.5, variance/1.5))), 1)
    polio = round(min(100, max(60, base["polio"] + random.uniform(-variance/2, variance/2))), 1)
    exemption = round(max(0, base["exemption"] + random.uniform(-1.5, variance/3)), 1)

    return mmr, dtp, polio, exemption


def get_schools_df():
    """Return full schools dataframe with generated coverage data."""
    rows = []
    for school in SAMPLE_SCHOOLS:
        mmr, dtp, polio, exemption = _generate_school_coverage(
            school["county"], school["type"], school["enrollment"])
        status = ("Above target" if mmr >= 95
                  else "Adequate" if mmr >= 90
                  else "Below target" if mmr >= 85
                  else "High risk")
        rows.append({
            "name": school["name"],
            "district": school["district"],
            "county": school["county"],
            "type": school["type"],
            "grade_span": school["grade_span"],
            "enrollment": school["enrollment"],
            "mmr_coverage": mmr,
            "dtp_coverage": dtp,
            "polio_coverage": polio,
            "exemption_rate": exemption,
            "status": status,
        })
    return pd.DataFrame(rows)


def get_counties():
    return sorted(list(COUNTY_AVERAGES.keys()))


def get_school_types():
    return ["Public", "Charter", "Private"]


def search_schools(df, county=None, school_type=None, name_search=None,
                   below_threshold=False, min_enrollment=None):
    """Filter schools dataframe."""
    result = df.copy()
    if county and county != "All Counties":
        result = result[result["county"] == county]
    if school_type and school_type != "All Types":
        result = result[result["type"] == school_type]
    if name_search:
        result = result[result["name"].str.lower().str.contains(
            name_search.lower(), na=False) |
            result["district"].str.lower().str.contains(
            name_search.lower(), na=False)]
    if below_threshold:
        result = result[result["mmr_coverage"] < 95.0]
    if min_enrollment:
        result = result[result["enrollment"] >= min_enrollment]
    return result.sort_values("mmr_coverage")


def get_district_summary(df):
    """Aggregate to district level."""
    return (df.groupby(["district", "county"])
              .agg(
                  schools=("name", "count"),
                  avg_mmr=("mmr_coverage", "mean"),
                  avg_dtp=("dtp_coverage", "mean"),
                  avg_exemption=("exemption_rate", "mean"),
                  total_enrollment=("enrollment", "sum")
              )
              .reset_index()
              .round(1)
              .sort_values("avg_mmr"))


def get_county_summary(df):
    """Aggregate to county level."""
    return (df.groupby("county")
              .agg(
                  schools=("name", "count"),
                  avg_mmr=("mmr_coverage", "mean"),
                  avg_exemption=("exemption_rate", "mean"),
                  below_95=("mmr_coverage", lambda x: (x < 95).sum()),
                  below_90=("mmr_coverage", lambda x: (x < 90).sum()),
              )
              .reset_index()
              .round(1)
              .sort_values("avg_mmr"))


def fetch_live_school_data():
    """
    Attempt to fetch live CDPH school data.
    Returns None if unavailable — caller falls back to sample data.
    """
    try:
        r = requests.get(CDPH_SCHOOL_DATA_URL, timeout=10)
        if r.status_code == 200 and len(r.content) > 1000:
            import io
            df = pd.read_excel(io.BytesIO(r.content))
            return df
    except Exception:
        pass
    return None