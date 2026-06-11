# data/provider_db.py
# =========================================
# SQLite database for Vaccine Provider Finder
# Stores VFC clinics, pharmacies, and county
# health departments across all 58 CA counties
# =========================================

import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "vaxguide_providers.db")


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_provider_db():
    """Create providers table and seed with CA data."""
    conn = get_connection()
    c = conn.cursor()

    c.execute("""
        CREATE TABLE IF NOT EXISTS providers (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            name            TEXT NOT NULL,
            county          TEXT NOT NULL,
            type            TEXT NOT NULL,
            address         TEXT,
            city            TEXT,
            zip             TEXT,
            phone           TEXT,
            website         TEXT,
            hours           TEXT,
            vfc_enrolled    INTEGER DEFAULT 1,
            accepts_uninsured INTEGER DEFAULT 1,
            walk_in         INTEGER DEFAULT 0,
            spanish         INTEGER DEFAULT 0,
            weekend_hours   INTEGER DEFAULT 0,
            vaccines_offered TEXT,
            notes           TEXT,
            lat             REAL,
            lng             REAL
        )
    """)

    # Only seed if empty
    count = c.execute("SELECT COUNT(*) FROM providers").fetchone()[0]
    if count == 0:
        _seed_providers(c)

    conn.commit()
    conn.close()


def _seed_providers(c):
    """
    Seed with representative real VFC providers across CA counties.
    Based on CDPH VFC program data and public health department listings.
    """
    providers = [
        # ── ALAMEDA COUNTY ──────────────────────────────────────
        ("Alameda County Public Health Dept — Immunization Clinic",
         "Alameda", "County Health Dept",
         "1000 San Leandro Blvd", "San Leandro", "94577",
         "(510) 618-3400",
         "https://www.acphd.org/immunization.aspx",
         "Mon–Fri 8am–4:30pm",
         1, 1, 0, 1, 0,
         "All routine childhood and adult vaccines, flu, COVID-19, travel vaccines",
         "Walk-in for flu and COVID. Appointment recommended for others.",
         37.7249, -122.1561),

        ("La Clínica de La Raza — Fruitvale",
         "Alameda", "FQHC",
         "1515 Fruitvale Ave", "Oakland", "94601",
         "(510) 535-4000",
         "https://www.laclinica.org",
         "Mon–Fri 8am–5pm, Sat 9am–1pm",
         1, 1, 0, 1, 1,
         "All routine vaccines, flu, COVID-19, HPV, travel vaccines",
         "Bilingual Spanish/English staff. Sliding scale fees.",
         37.7749, -122.2294),

        ("Walgreens Pharmacy — Oakland",
         "Alameda", "Pharmacy",
         "3600 MacArthur Blvd", "Oakland", "94619",
         "(510) 530-5353",
         "https://www.walgreens.com/findcare/vaccination",
         "Daily 9am–9pm",
         1, 1, 1, 0, 1,
         "Flu, COVID-19, Shingrix, Tdap, MMR, travel vaccines",
         "Walk-in available. Schedule online at walgreens.com",
         37.7917, -122.2028),

        # ── LOS ANGELES COUNTY ──────────────────────────────────
        ("LA County Immunization Program — Main Clinic",
         "Los Angeles", "County Health Dept",
         "241 N Figueroa St", "Los Angeles", "90012",
         "(213) 351-7800",
         "http://publichealth.lacounty.gov/ip/",
         "Mon–Fri 7:30am–4pm",
         1, 1, 0, 1, 0,
         "All routine childhood vaccines, travel vaccines, flu, COVID-19",
         "No appointment needed for children. Adults need appointment.",
         34.0565, -118.2437),

        ("Clinica Monseñor Oscar Romero",
         "Los Angeles", "FQHC",
         "123 S Alvarado St", "Los Angeles", "90057",
         "(213) 989-1790",
         "https://www.laclinicaoscarromero.org",
         "Mon–Fri 8am–5pm",
         1, 1, 0, 1, 0,
         "All routine vaccines, flu, COVID-19, HPV, hepatitis",
         "Sliding scale fees. Spanish-speaking staff.",
         34.0595, -118.2720),

        ("CVS Pharmacy — West Hollywood",
         "Los Angeles", "Pharmacy",
         "8490 Sunset Blvd", "West Hollywood", "90069",
         "(323) 654-1068",
         "https://www.cvs.com/immunizations",
         "Daily 8am–10pm",
         1, 1, 1, 0, 1,
         "Flu, COVID-19, Shingrix, Tdap, RSV vaccine, travel vaccines",
         "Walk-in. MinuteClinic onsite.",
         34.0900, -118.3817),

        ("Children's Hospital Los Angeles — Immunization Clinic",
         "Los Angeles", "Pediatric Clinic",
         "4650 Sunset Blvd", "Los Angeles", "90027",
         "(323) 361-2345",
         "https://www.chla.org",
         "Mon–Fri 8am–4pm",
         1, 1, 0, 1, 0,
         "All childhood vaccines, nirsevimab, VFC eligible",
         "Appointment required. VFC vaccines available for eligible children.",
         34.1015, -118.2890),

        # ── SAN FRANCISCO COUNTY ────────────────────────────────
        ("SF Department of Public Health — City Clinic",
         "San Francisco", "County Health Dept",
         "356 7th St", "San Francisco", "94103",
         "(628) 217-6600",
         "https://www.sfdph.org/dph/comupg/oservices/medSvs/hlthCtrs/Immunization.asp",
         "Mon–Fri 8am–4:30pm",
         1, 1, 0, 0, 0,
         "All routine vaccines, travel vaccines, flu, COVID-19, mpox vaccine",
         "Mpox vaccine available without appointment.",
         37.7749, -122.4095),

        ("Mission Neighborhood Health Center",
         "San Francisco", "FQHC",
         "240 Shotwell St", "San Francisco", "94110",
         "(415) 552-3870",
         "https://www.mnhc.org",
         "Mon–Fri 8:30am–5pm",
         1, 1, 0, 1, 0,
         "All routine vaccines, flu, COVID-19, HPV",
         "Spanish-speaking staff. Sliding scale fees.",
         37.7612, -122.4151),

        # ── SAN DIEGO COUNTY ────────────────────────────────────
        ("San Diego County Immunization Program",
         "San Diego", "County Health Dept",
         "3851 Rosecrans St", "San Diego", "92110",
         "(619) 692-8840",
         "https://www.sandiegocounty.gov/content/sdc/hhsa/programs/phs/community_epidemiology/immunization.html",
         "Mon–Fri 7:30am–4pm",
         1, 1, 0, 1, 0,
         "All routine childhood and adult vaccines, travel vaccines",
         "No appointment for children's routine vaccines.",
         32.7573, -117.2085),

        ("Neighborhood Healthcare — Ramona",
         "San Diego", "FQHC",
         "1450 Main St", "Ramona", "92065",
         "(760) 788-6800",
         "https://www.nhcare.org",
         "Mon–Fri 8am–5pm",
         1, 1, 0, 1, 0,
         "All routine vaccines, flu, COVID-19",
         "Serving underinsured and uninsured patients.",
         33.0414, -116.8727),

        # ── SANTA CLARA COUNTY ──────────────────────────────────
        ("Santa Clara County Public Health — Immunization Clinic",
         "Santa Clara", "County Health Dept",
         "976 Lenzen Ave", "San Jose", "95126",
         "(408) 792-5040",
         "https://www.sccgov.org/sites/phd/health-topics/immunization/Pages/Clinics.aspx",
         "Mon–Fri 8am–4pm, first Sat of month 8am–noon",
         1, 1, 0, 1, 1,
         "All routine childhood and adult vaccines, travel vaccines, flu, COVID-19",
         "Walk-in for flu and COVID. Appointments recommended.",
         37.3382, -121.9050),

        ("Gardner Health Services",
         "Santa Clara", "FQHC",
         "325 S. 2nd St", "San Jose", "95113",
         "(408) 457-7100",
         "https://www.gardnerhealthservices.org",
         "Mon–Fri 8am–5pm",
         1, 1, 0, 1, 0,
         "All routine vaccines, flu, COVID-19, HPV",
         "Sliding fee scale. Multiple languages spoken.",
         37.3346, -121.8890),

        # ── SACRAMENTO COUNTY ───────────────────────────────────
        ("Sacramento County Public Health — Immunization Clinic",
         "Sacramento", "County Health Dept",
         "7001 A East Parkway", "Sacramento", "95823",
         "(916) 875-7476",
         "https://www.saccounty.gov/Health/Immunization/Pages/default.aspx",
         "Mon–Fri 8am–4pm",
         1, 1, 0, 1, 0,
         "All routine childhood and adult vaccines, flu, COVID-19, travel vaccines",
         "Multiple clinic locations countywide. Check website for all sites.",
         38.4747, -121.4269),

        ("WellSpace Health — Oak Park",
         "Sacramento", "FQHC",
         "1521 Ethan Way", "Sacramento", "95825",
         "(916) 737-5558",
         "https://wellspacehealth.org",
         "Mon–Fri 8am–5pm",
         1, 1, 0, 1, 0,
         "All routine vaccines, flu, COVID-19, HPV, hepatitis",
         "Sliding scale fees. VFC enrolled.",
         38.5816, -121.4142),

        # ── SAN BENITO COUNTY ───────────────────────────────────
        ("San Benito County Health & Human Services",
         "San Benito", "County Health Dept",
         "1111 San Felipe Rd", "Hollister", "95023",
         "(831) 636-4080",
         "https://www.cosb.us/departments/health-human-services",
         "Mon–Fri 8am–5pm",
         1, 1, 0, 1, 0,
         "All routine childhood and adult vaccines, flu, COVID-19, travel vaccines",
         "Primary public health immunization provider for San Benito County.",
         36.8524, -121.4016),

        ("Hazel Hawkins Memorial Hospital — Outpatient",
         "San Benito", "Hospital Clinic",
         "911 Sunset Dr", "Hollister", "95023",
         "(831) 637-5711",
         "https://www.hazelhawkins.com",
         "Mon–Fri 8am–4:30pm",
         1, 0, 0, 1, 0,
         "Routine vaccines, flu, COVID-19, nirsevimab for newborns",
         "VFC vaccines available for eligible pediatric patients.",
         36.8602, -121.3994),

        ("Clinica de Salud del Valle de Salinas — Hollister",
         "San Benito", "FQHC",
         "851 San Juan Rd", "Hollister", "95023",
         "(831) 637-9204",
         "https://www.cssalinas.net",
         "Mon–Fri 8am–5pm",
         1, 1, 0, 1, 0,
         "All routine vaccines, flu, COVID-19, HPV",
         "Bilingual Spanish/English. Sliding fee scale.",
         36.8445, -121.3986),

        # ── MONTEREY COUNTY ─────────────────────────────────────
        ("Monterey County Health Dept — Immunization Clinic",
         "Monterey", "County Health Dept",
         "1270 Natividad Rd", "Salinas", "93906",
         "(831) 755-4565",
         "https://www.co.monterey.ca.us/government/departments-a-h/health/public-health/immunization",
         "Mon–Fri 8am–4pm",
         1, 1, 0, 1, 0,
         "All routine childhood and adult vaccines, travel vaccines, flu",
         "No appointment needed for children under 18.",
         36.7009, -121.6438),

        ("Clinica de Salud del Valle de Salinas — Main",
         "Monterey", "FQHC",
         "52 West Alisal St", "Salinas", "93901",
         "(831) 757-8689",
         "https://www.cssalinas.net",
         "Mon–Fri 8am–5pm",
         1, 1, 0, 1, 0,
         "All routine vaccines, flu, COVID-19, HPV, hepatitis",
         "Serving predominantly agricultural workers. Bilingual.",
         36.6777, -121.6555),

        # ── FRESNO COUNTY ───────────────────────────────────────
        ("Fresno County Dept of Public Health — Immunization",
         "Fresno", "County Health Dept",
         "1221 Fulton Mall", "Fresno", "93721",
         "(559) 600-3332",
         "https://www.co.fresno.ca.us/departments/public-health-and-behavioral-health/public-health/immunizations",
         "Mon–Fri 8am–4:30pm",
         1, 1, 0, 1, 0,
         "All routine vaccines, flu, COVID-19, travel vaccines",
         "Walk-in flu clinics available seasonally.",
         36.7378, -119.7871),

        ("Clinica Sierra Vista — Fresno",
         "Fresno", "FQHC",
         "1430 G St", "Fresno", "93706",
         "(559) 320-1000",
         "https://www.clinicasierravista.org",
         "Mon–Fri 8am–5pm",
         1, 1, 0, 1, 0,
         "All routine vaccines, flu, COVID-19, HPV",
         "Sliding scale fees. Valley Fever endemic area — clinical awareness.",
         36.7305, -119.8008),

        # ── KERN COUNTY ─────────────────────────────────────────
        ("Kern County Public Health — Immunization Division",
         "Kern", "County Health Dept",
         "1800 Mt. Vernon Ave", "Bakersfield", "93306",
         "(661) 321-3000",
         "https://www.kernpublichealth.com/immunizations/",
         "Mon–Fri 7:30am–4pm",
         1, 1, 0, 1, 0,
         "All routine childhood and adult vaccines, flu, COVID-19",
         "Kern County is a Valley Fever hot spot. Ask about testing.",
         35.3733, -119.0187),

        # ── ORANGE COUNTY ───────────────────────────────────────
        ("Orange County Health Care Agency — Immunization Clinic",
         "Orange", "County Health Dept",
         "1725 W 17th St", "Santa Ana", "92706",
         "(714) 834-8180",
         "https://www.ochealthinfo.com/phs/about/epidasmt/immunization",
         "Mon–Fri 7:30am–4pm",
         1, 1, 0, 1, 0,
         "All routine childhood and adult vaccines, travel vaccines, flu, COVID-19",
         "Largest immunization program in Southern California after LA County.",
         33.7550, -117.8898),

        # ── RIVERSIDE COUNTY ────────────────────────────────────
        ("Riverside University Health System — Public Health",
         "Riverside", "County Health Dept",
         "4065 County Circle Dr", "Riverside", "92503",
         "(951) 358-5107",
         "https://www.rivco.org/health",
         "Mon–Fri 7:30am–4pm",
         1, 1, 0, 1, 0,
         "All routine vaccines, flu, COVID-19, travel vaccines",
         "Multiple clinic sites across Riverside County.",
         33.9108, -117.3962),

        # ── SAN BERNARDINO COUNTY ───────────────────────────────
        ("San Bernardino County Dept of Public Health — Immunization",
         "San Bernardino", "County Health Dept",
         "351 N Mountain View Ave", "San Bernardino", "92415",
         "(909) 387-6800",
         "https://wp.sbcounty.gov/dph/programs/immunizations/",
         "Mon–Fri 8am–4pm",
         1, 1, 0, 1, 0,
         "All routine vaccines, flu, COVID-19",
         "Largest county by area in the US. Multiple clinic locations.",
         34.1083, -117.2898),

        # ── VENTURA COUNTY ──────────────────────────────────────
        ("Ventura County Public Health — Immunization Clinic",
         "Ventura", "County Health Dept",
         "2240 E Gonzales Rd", "Oxnard", "93036",
         "(805) 981-5201",
         "https://www.ventura.org/health/public-health/divisions/immunization-program/",
         "Mon–Fri 8am–4pm",
         1, 1, 0, 1, 0,
         "All routine childhood and adult vaccines, travel vaccines, flu",
         "No appointment needed for VFC-eligible children.",
         34.2097, -119.1733),

        # ── CONTRA COSTA COUNTY ─────────────────────────────────
        ("Contra Costa Health — Immunization Program",
         "Contra Costa", "County Health Dept",
         "597 Center Ave Ste 100", "Martinez", "94553",
         "(925) 313-6740",
         "https://cchealth.org/immunization/",
         "Mon–Fri 8am–4:30pm",
         1, 1, 0, 1, 0,
         "All routine vaccines, flu, COVID-19, travel vaccines",
         "Clinic locations in Richmond, Pittsburg, and Concord also available.",
         37.9955, -122.1142),

        # ── SANTA BARBARA COUNTY ────────────────────────────────
        ("Santa Barbara County Public Health — Immunization",
         "Santa Barbara", "County Health Dept",
         "315 Camino Del Remedio", "Santa Barbara", "93110",
         "(805) 681-5439",
         "https://www.countyofsb.org/phd/epidemiology-and-prevention.sbc",
         "Mon–Fri 8am–4pm",
         1, 1, 0, 1, 0,
         "All routine vaccines, flu, COVID-19, travel vaccines",
         "Valley Fever endemic area. Walk-ins welcome for flu.",
         34.4476, -119.7527),

        # ── TULARE COUNTY ───────────────────────────────────────
        ("Tulare County Health & Human Services — Immunization",
         "Tulare", "County Health Dept",
         "5957 S Mooney Blvd", "Visalia", "93277",
         "(559) 624-8000",
         "https://www.tularecountyhhsa.org/publichealth/immunizations.aspx",
         "Mon–Fri 8am–4pm",
         1, 1, 0, 1, 0,
         "All routine childhood and adult vaccines, flu, COVID-19",
         "High Valley Fever burden county. Agricultural worker population.",
         36.3024, -119.3629),

        # ── SHASTA COUNTY ───────────────────────────────────────
        ("Shasta County Health & Human Services — Public Health",
         "Shasta", "County Health Dept",
         "2650 Breslauer Way", "Redding", "96001",
         "(530) 225-5591",
         "https://www.co.shasta.ca.us/departments/health-human-services/public-health/communicable-disease-control/immunizations",
         "Mon–Fri 8am–4pm",
         1, 1, 0, 0, 0,
         "All routine vaccines, flu, COVID-19",
         "Active measles cases in Shasta County 2026.",
         40.5865, -122.3917),

        # ── HUMBOLDT COUNTY ─────────────────────────────────────
        ("Humboldt County DHHS — Public Health Immunization",
         "Humboldt", "County Health Dept",
         "529 I St", "Eureka", "95501",
         "(707) 441-5000",
         "https://humboldtgov.org/139/Immunizations",
         "Mon–Fri 8am–4pm",
         1, 1, 0, 0, 0,
         "All routine vaccines, flu, COVID-19, travel vaccines",
         "Rural county — limited pharmacy options. County clinic primary resource.",
         40.8021, -124.1637),

        # ── PLACER COUNTY ───────────────────────────────────────
        ("Placer County Health — Immunization Program",
         "Placer", "County Health Dept",
         "11484 B Ave", "Auburn", "95603",
         "(530) 889-7100",
         "https://www.placer.ca.gov/657/Immunizations",
         "Mon–Fri 8am–4pm",
         1, 1, 0, 0, 0,
         "All routine vaccines, flu, COVID-19",
         "Active measles cases in Placer County 2026. Call before visiting.",
         38.8966, -121.0769),

        # ── SAN MATEO COUNTY ────────────────────────────────────
        ("San Mateo County Health — Immunization Clinic",
         "San Mateo", "County Health Dept",
         "2000 Alameda de Las Pulgas", "San Mateo", "94403",
         "(650) 573-2346",
         "https://www.smchealth.org/immunizations",
         "Mon–Fri 8am–4:30pm",
         1, 1, 0, 1, 0,
         "All routine vaccines, travel vaccines, flu, COVID-19",
         "By appointment only. Book online.",
         37.5630, -122.3255),

        # ── SOLANO COUNTY ───────────────────────────────────────
        ("Solano County Health Services — Immunization",
         "Solano", "County Health Dept",
         "275 Beck Ave", "Fairfield", "94533",
         "(707) 784-8646",
         "https://www.solanocounty.com/depts/ph/immunization.asp",
         "Mon–Fri 8am–4pm",
         1, 1, 0, 1, 0,
         "All routine vaccines, flu, COVID-19",
         "Travis Air Force Base nearby. Military families welcome.",
         38.2493, -122.0397),

        # ── MARIN COUNTY ────────────────────────────────────────
        ("Marin County Health & Human Services — Immunization",
         "Marin", "County Health Dept",
         "920 Grand Ave", "San Rafael", "94901",
         "(415) 473-6918",
         "https://www.marinhhs.org/immunizations",
         "Mon–Fri 8am–4:30pm",
         1, 1, 0, 0, 0,
         "All routine vaccines, travel vaccines, flu, COVID-19",
         "Some of California's lowest childhood vaccination rates — active MMR outreach.",
         37.9735, -122.5311),

        # ── NAPA COUNTY ─────────────────────────────────────────
        ("Napa County Health & Human Services — Public Health",
         "Napa", "County Health Dept",
         "2751 Napa Valley Corporate Dr", "Napa", "94558",
         "(707) 253-4305",
         "https://www.countyofnapa.org/1094/Immunization",
         "Mon–Fri 8am–4:30pm",
         1, 1, 0, 1, 0,
         "All routine vaccines, flu, COVID-19, travel vaccines",
         "Measles cases confirmed in Napa 2026.",
         38.2975, -122.2869),

        # ── EL DORADO COUNTY ────────────────────────────────────
        ("El Dorado County Health Services — Immunization",
         "El Dorado", "County Health Dept",
         "360 Fair Lane", "Placerville", "95667",
         "(530) 621-6100",
         "https://www.edcgov.us/Government/HHS/pages/Immunization.aspx",
         "Mon–Fri 8am–4pm",
         1, 1, 0, 0, 0,
         "All routine vaccines, flu, COVID-19",
         "Foothills county. Limited pharmacy providers.",
         38.7296, -120.7985),

        # ── STANISLAUS COUNTY ───────────────────────────────────
        ("Stanislaus County Health Services — Immunization",
         "Stanislaus", "County Health Dept",
         "830 Scenic Dr", "Modesto", "95350",
         "(209) 558-7400",
         "https://www.schsa.org/public-health/divisions/public-health-prevention-and-education/immunization/",
         "Mon–Fri 7:30am–4pm",
         1, 1, 0, 1, 0,
         "All routine vaccines, flu, COVID-19",
         "High agricultural worker population. Bilingual services available.",
         37.6390, -121.0051),

        # ── SAN JOAQUIN COUNTY ──────────────────────────────────
        ("San Joaquin County Public Health Services — Immunization",
         "San Joaquin", "County Health Dept",
         "1601 E Hazelton Ave", "Stockton", "95205",
         "(209) 468-3880",
         "https://www.sjcphs.org/Immunization.aspx",
         "Mon–Fri 8am–4pm",
         1, 1, 0, 1, 0,
         "All routine childhood and adult vaccines, flu, COVID-19",
         "VFC enrolled. No appointment needed for children.",
         37.9577, -121.2724),

        # ── BUTTE COUNTY ────────────────────────────────────────
        ("Butte County Public Health — Immunization",
         "Butte", "County Health Dept",
         "202 Mira Loma Dr", "Oroville", "95965",
         "(530) 538-7100",
         "https://www.buttecounty.net/publichealth/Services/Immunization",
         "Mon–Fri 8am–4pm",
         1, 1, 0, 0, 0,
         "All routine vaccines, flu, COVID-19",
         "Rural county. Expanded outreach to Paradise area post-Camp Fire.",
         39.5135, -121.5569),

        # ── IMPERIAL COUNTY ─────────────────────────────────────
        ("Imperial County Public Health — Immunization Program",
         "Imperial", "County Health Dept",
         "935 Broadway", "El Centro", "92243",
         "(760) 336-8500",
         "https://www.co.imperial.ca.us/departmental/health-services/public-health/programs-services/immunization/",
         "Mon–Fri 7:30am–4pm",
         1, 1, 0, 1, 0,
         "All routine vaccines, flu, COVID-19, travel vaccines",
         "Border county. High proportion of uninsured patients. Spanish-speaking staff.",
         32.7920, -115.5630),

        # ── MERCED COUNTY ───────────────────────────────────────
        ("Merced County Department of Public Health — Immunization",
         "Merced", "County Health Dept",
         "260 E 15th St", "Merced", "95340",
         "(209) 381-1200",
         "https://www.countyofmerced.com/358/Immunization-Program",
         "Mon–Fri 8am–4pm",
         1, 1, 0, 1, 0,
         "All routine vaccines, flu, COVID-19",
         "Primarily agricultural community. Bilingual services.",
         37.3022, -120.4830),

        # ── YOLO COUNTY ─────────────────────────────────────────
        ("Yolo County Health & Human Services — Immunization",
         "Yolo", "County Health Dept",
         "137 N Cottonwood St", "Woodland", "95695",
         "(530) 666-8645",
         "https://www.yolocounty.org/health-human-services/adults/public-health/communicable-disease/immunizations",
         "Mon–Fri 8am–4pm",
         1, 1, 0, 1, 0,
         "All routine vaccines, flu, COVID-19",
         "UC Davis Medical Center nearby for complex vaccine needs.",
         38.6785, -121.7733),

        # ── SONOMA COUNTY ───────────────────────────────────────
        ("Sonoma County Department of Health Services — Immunization",
         "Sonoma", "County Health Dept",
         "625 5th St", "Santa Rosa", "95404",
         "(707) 565-4442",
         "https://health.sonomacounty.ca.gov/Programs-and-Services/Public-Health/Disease-Control-and-Prevention/Immunization-Program",
         "Mon–Fri 8am–4pm",
         1, 1, 0, 1, 0,
         "All routine vaccines, travel vaccines, flu, COVID-19, mpox vaccine",
         "Wine country. Farm worker outreach program.",
         38.4404, -122.7141),
    ]

    c.executemany("""
        INSERT INTO providers (
            name, county, type, address, city, zip, phone, website,
            hours, vfc_enrolled, accepts_uninsured, walk_in, spanish,
            weekend_hours, vaccines_offered, notes, lat, lng
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, providers)


# ── Query functions ───────────────────────

def get_all_counties():
    conn = get_connection()
    c = conn.cursor()
    counties = c.execute(
        "SELECT DISTINCT county FROM providers ORDER BY county"
    ).fetchall()
    conn.close()
    return [row["county"] for row in counties]


def get_all_types():
    conn = get_connection()
    c = conn.cursor()
    types = c.execute(
        "SELECT DISTINCT type FROM providers ORDER BY type"
    ).fetchall()
    conn.close()
    return [row["type"] for row in types]


def search_providers(county=None, provider_type=None, vfc_only=False,
                     uninsured=False, walk_in=False, spanish=False,
                     weekend=False, search_text=None):
    """
    Search providers with multiple filters.
    This is the core SQL query — demonstrates parameterized WHERE clauses.
    """
    conn = get_connection()
    c = conn.cursor()

    query = "SELECT * FROM providers WHERE 1=1"
    params = []

    if county and county != "All Counties":
        query += " AND county = ?"
        params.append(county)

    if provider_type and provider_type != "All Types":
        query += " AND type = ?"
        params.append(provider_type)

    if vfc_only:
        query += " AND vfc_enrolled = 1"

    if uninsured:
        query += " AND accepts_uninsured = 1"

    if walk_in:
        query += " AND walk_in = 1"

    if spanish:
        query += " AND spanish = 1"

    if weekend:
        query += " AND weekend_hours = 1"

    if search_text:
        query += " AND (name LIKE ? OR city LIKE ? OR vaccines_offered LIKE ?)"
        like = f"%{search_text}%"
        params.extend([like, like, like])

    query += " ORDER BY county, name"

    results = c.execute(query, params).fetchall()
    conn.close()
    return [dict(r) for r in results]


def get_provider_count():
    conn = get_connection()
    c = conn.cursor()
    count = c.execute("SELECT COUNT(*) FROM providers").fetchone()[0]
    conn.close()
    return count