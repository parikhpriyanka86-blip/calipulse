# data/diseases.py — VaxGuide
# Updated March 2026 — CDPH & CDC sourced

DISEASES = [

    # ══════════════════════════════════════
    # RESPIRATORY DISEASES
    # ══════════════════════════════════════

    {
        "id": "covid19",
        "name": "COVID-19",
        "scientific_name": "SARS-CoV-2",
        "category": "Respiratory",
        "emoji": "🦠",
        "color": "#2563eb",
        "severity": "Moderate–Severe",
        "vaccine_available": True,
        "reportable_ca": True,
        "last_updated": "March 2026",

        "at_a_glance": {
            "Transmission": "Airborne / Droplet",
            "Incubation": "2–14 days",
            "Contagious Period": "2 days before to 10 days after symptoms",
            "Vaccine": "Yes — annual updated formula",
        },

        "hero_stat": "1+ million US deaths since 2020",
        "hero_context": "Ongoing — updated vaccines available for all ages 6 months+",

        "overview": (
            "COVID-19 is caused by the SARS-CoV-2 coronavirus and primarily affects the respiratory system, "
            "though it can impact multiple organ systems. First identified in late 2019, it became a global "
            "pandemic responsible for over 1 million deaths in the United States alone. The virus continues "
            "to circulate with updated variants. Annual updated vaccines are strongly recommended by CDPH "
            "for everyone 6 months and older."
        ),

        "case_data": {
            "type": "bar",
            "title": "US COVID-19 Deaths by Year (CDC)",
            "x": ["2020", "2021", "2022", "2023", "2024", "2025"],
            "y": [385000, 460000, 244000, 75000, 50000, 35000],
            "color": "#2563eb",
            "note": "Source: CDC. Deaths declining due to vaccination and immunity."
        },

        "symptoms_common": [
            "Fever or chills",
            "Cough (dry or productive)",
            "Shortness of breath or difficulty breathing",
            "Fatigue",
            "Muscle or body aches",
            "Headache",
            "New loss of taste or smell",
            "Sore throat",
            "Congestion or runny nose",
            "Nausea, vomiting, or diarrhea",
        ],
        "symptoms_severe": [
            "Trouble breathing",
            "Persistent chest pain or pressure",
            "New confusion or inability to stay awake",
            "Pale, gray, or blue-colored skin, lips, or nail beds",
        ],
        "when_to_seek_care": "Call 911 for any severe symptom. Contact your provider immediately if at high risk.",

        "transmission_routes": [
            "Airborne — tiny particles (aerosols) that linger in the air",
            "Respiratory droplets from coughing, sneezing, or talking",
            "Close contact with an infected person",
            "Touching contaminated surfaces then touching face (less common)",
        ],
        "transmission_detail": (
            "SARS-CoV-2 spreads mainly through airborne transmission. "
            "Poorly ventilated indoor spaces carry the highest risk. "
            "A person is most contagious in the 2 days before and first 5 days after symptoms begin."
        ),

        "high_risk_groups": [
            "Adults 65 years and older",
            "People with chronic lung disease (COPD, asthma)",
            "People with heart disease or diabetes",
            "Immunocompromised individuals",
            "Pregnant people",
            "People with obesity (BMI 30+)",
            "People with chronic kidney or liver disease",
        ],

        "prevention": [
            "Stay up to date with COVID-19 vaccination — annual updated formula",
            "Improve ventilation in indoor spaces",
            "Wear a well-fitted mask in crowded indoor settings if at high risk",
            "Test before visiting high-risk individuals",
            "Stay home when sick",
            "Wash hands frequently",
        ],

        "treatment": [
            "Antiviral medications (Paxlovid, Lagevrio) — start within 5 days of symptoms",
            "Monoclonal antibodies for high-risk patients",
            "Supportive care: rest, fluids, fever reducers",
            "Hospital care for severe cases — oxygen, mechanical ventilation if needed",
            "Do NOT use unproven treatments",
        ],
        "treatment_note": "Antivirals are most effective when started early. High-risk individuals should seek testing and treatment immediately after symptom onset.",

        "current_situation": (
            "COVID-19 continues to circulate at low to moderate levels nationally as of March 2026. "
            "Updated vaccines for the 2025–2026 season are available and recommended. "
            "Adults 65+ and immunocompromised individuals may receive additional doses. "
            "CDPH recommends vaccination for all Californians 6 months and older."
        ),
        "ca_situation": (
            "California continues to monitor COVID-19 activity through wastewater surveillance, "
            "emergency department visits, and laboratory testing. "
            "CDPH urges all Californians to stay up to date with updated vaccines."
        ),

        "cdc_link": "https://www.cdc.gov/covid/index.html",
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/COVID-19/",
        "ca_reporting_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Reportable-Disease-and-Conditions.aspx",
    },

    {
        "id": "influenza",
        "name": "Influenza (Flu)",
        "scientific_name": "Influenza A and B viruses",
        "category": "Respiratory",
        "emoji": "🤧",
        "color": "#d97706",
        "severity": "Mild–Severe",
        "vaccine_available": True,
        "reportable_ca": True,
        "last_updated": "March 2026",

        "at_a_glance": {
            "Transmission": "Airborne / Droplet",
            "Incubation": "1–4 days (average 2 days)",
            "Contagious Period": "1 day before to 5–7 days after symptoms",
            "Vaccine": "Yes — annual update every season",
        },

        "hero_stat": "26 million US illnesses this season",
        "hero_context": "340,000 hospitalizations · 21,000 deaths · 101 pediatric deaths · 85% were unvaccinated",

        "overview": (
            "Influenza (flu) is a contagious respiratory illness caused by influenza A and B viruses "
            "that infect the nose, throat, and lungs. It can cause mild to severe illness and at times lead to death. "
            "The flu is different from a cold — it comes on suddenly and is typically more severe. "
            "Every year the flu vaccine is updated to match the strains expected to circulate that season. "
            "CDPH strongly recommends annual vaccination for everyone 6 months and older."
        ),

        "case_data": {
            "type": "line",
            "title": "CA Influenza Test Positivity — 2025-26 Season (CDPH)",
            "x": ["Oct W1","Oct W3","Nov W1","Nov W3","Dec W1","Dec W3",
                  "Jan W1","Jan W2","Jan W3","Feb W1","Feb W3","Mar W1","Mar W2"],
            "y": [1.8, 3.2, 5.3, 8.1, 12.4, 18.6, 22.3, 27.8, 24.5, 20.1, 17.2, 14.8, 14.1],
            "color": "#d97706",
            "note": "Source: CDPH Sentinel Clinical Laboratories. Peak: 27.8% on Jan 13, 2026."
        },

        "symptoms_common": [
            "Sudden onset fever or feeling feverish/chills",
            "Cough",
            "Sore throat",
            "Runny or stuffy nose",
            "Muscle or body aches",
            "Headaches",
            "Fatigue",
            "Vomiting and diarrhea (more common in children)",
        ],
        "symptoms_severe": [
            "Difficulty breathing or shortness of breath",
            "Persistent chest pain or pressure",
            "Ongoing dizziness or confusion",
            "Severe or persistent vomiting",
            "Seizures",
            "Not urinating (sign of dehydration)",
        ],
        "when_to_seek_care": "Seek care immediately if experiencing difficulty breathing, persistent chest pain, confusion, or if a child has fever with rash.",

        "transmission_routes": [
            "Respiratory droplets when infected person coughs, sneezes, or talks",
            "Airborne particles in close proximity",
            "Touching contaminated surfaces then touching mouth, nose, or eyes",
        ],
        "transmission_detail": (
            "Flu spreads mainly through droplets. You can spread flu before you even know you're sick. "
            "Most healthy adults can infect others from 1 day before symptoms develop to 5–7 days after. "
            "Children and immunocompromised people may spread it for longer."
        ),

        "high_risk_groups": [
            "Adults 65 years and older",
            "Children younger than 5 (especially under 2)",
            "Pregnant people",
            "People with chronic medical conditions (asthma, diabetes, heart disease)",
            "People with BMI of 40 or higher",
            "Immunocompromised individuals",
            "Residents of nursing homes and long-term care facilities",
        ],

        "prevention": [
            "Annual flu vaccine — the single most important prevention step",
            "Wash hands frequently with soap and water for at least 20 seconds",
            "Avoid close contact with sick people",
            "Stay home when sick — do not go to work or school",
            "Cover coughs and sneezes with a tissue or elbow",
            "Avoid touching your eyes, nose, and mouth",
            "Clean and disinfect frequently touched surfaces",
        ],

        "treatment": [
            "Antiviral drugs (oseltamivir/Tamiflu, baloxavir/Xofluza) — start within 48 hours",
            "Rest and stay hydrated",
            "Acetaminophen or ibuprofen for fever and body aches",
            "Do NOT give aspirin to children or teenagers with flu (risk of Reye syndrome)",
            "Hospital care for severe cases",
        ],
        "treatment_note": "Antivirals work best when started within 48 hours of symptom onset. High-risk individuals should call their provider immediately — do not wait for symptoms to worsen.",

        "immunization": {
            "why_important": (
                "Flu viruses change constantly — the strains circulating this year are different from last year. "
                "The vaccine is updated every season to match what is expected to circulate. "
                "Even in a year with lower effectiveness (like 2025-26 with the H3N2 subclade K mismatch), "
                "vaccination still reduces hospitalization by 30-40% and prevents severe illness and death. "
                "In 2024-25, flu vaccination prevented 5 million medical visits, 180,000 hospitalizations, "
                "and 12,000 deaths in the US. This season: 26 million illnesses, 340,000 hospitalizations, "
                "and 21,000 deaths despite vaccination — imagine the toll without it."
            ),
            "why_annual": (
                "Three reasons you need a new shot every year: "
                "(1) Flu viruses mutate rapidly — last year's vaccine may not match this year's strains. "
                "(2) Your immunity from vaccination wanes over the course of a year. "
                "(3) The vaccine itself is updated annually by the FDA and WHO to best match circulating strains."
            ),
            "schedules": [
                {
                    "group": "Everyone 6 months and older",
                    "color": "#d97706",
                    "doses": "1 dose annually",
                    "schedule": "September–October preferred. Get it as soon as available.",
                    "effectiveness": "33% overall (2025-26) · 39% in children · 22% in adults 65+",
                    "notes": "Even lower effectiveness still prevents severe illness. Get vaccinated regardless.",
                },
                {
                    "group": "Children 6 months–8 years (first time ever vaccinated)",
                    "color": "#b45309",
                    "doses": "2 doses, 4 weeks apart",
                    "schedule": "First season only. All subsequent seasons: 1 dose.",
                    "effectiveness": "39% against infection · Higher against hospitalization",
                    "notes": "Second dose must be given at least 4 weeks after the first. Aim to complete by end of October.",
                },
                {
                    "group": "Adults 65+ — High-dose or Adjuvanted preferred",
                    "color": "#92400e",
                    "doses": "1 dose annually",
                    "schedule": "September–October. High-dose (Fluzone HD), adjuvanted (Fluad), or recombinant (Flublok) preferred.",
                    "effectiveness": "High-dose: ~24% more effective than standard in adults 65+",
                    "notes": "ACIP preferentially recommends high-dose, adjuvanted, or recombinant vaccine for adults 65+. Standard dose is acceptable if others unavailable.",
                },
                {
                    "group": "Pregnant people",
                    "color": "#d97706",
                    "doses": "1 dose per pregnancy",
                    "schedule": "Any trimester — ideally early in flu season (September–October)",
                    "effectiveness": "Reduces infant hospitalization in first 6 months of life",
                    "notes": "Flu during pregnancy increases risk of premature birth. Maternal antibodies protect newborn before they can be vaccinated.",
                },
            ],
            "vaccine_types": [
                {"name": "Fluzone High-Dose", "for": "Adults 65+", "route": "Injection", "note": "4x antigen — stronger immune response"},
                {"name": "Fluad (adjuvanted)", "for": "Adults 65+", "route": "Injection", "note": "MF59 adjuvant boosts immune response"},
                {"name": "Flublok (recombinant)", "for": "Ages 9+ (2025-26 update)", "route": "Injection", "note": "No egg — preferred for egg allergy"},
                {"name": "FluMist (nasal spray)", "for": "Healthy ages 2–49", "route": "Nasal spray", "note": "Live attenuated. FDA approved for self/caregiver administration 2025."},
                {"name": "Standard dose IIV", "for": "Ages 6 months+", "route": "Injection", "note": "Most widely available. Thimerosal-free formulations recommended 2025-26."},
            ],
            "benefits": [
                "Reduces risk of flu illness by 33% overall this season (39% in children)",
                "Reduces flu hospitalization — critical for high-risk groups",
                "Reduces risk of flu-associated death",
                "If vaccinated and still get flu — illness is less severe and shorter",
                "Protects people around you — especially infants, elderly, immunocompromised",
                "Can be given same day as COVID-19, RSV, and other vaccines",
                "Covered by most insurance including Medi-Cal at no cost",
                "Reduces antibiotic use — flu causes secondary bacterial infections",
            ],
            "post_exposure": None,
            "where_to_get": (
                "Available at your doctor's office, pharmacies (Walgreens, CVS, Rite Aid, Costco, Safeway), "
                "and county health departments. Schedule at MyTurn.ca.gov. "
                "Covered by most insurance including Medi-Cal. VFC program for uninsured children under 19."
            ),
        },

        "current_situation": (
            "The 2025–26 flu season is the 3rd most severe since 2010. "
            "CDC estimates: 26 million illnesses, 340,000 hospitalizations, 21,000 deaths as of February 28, 2026. "
            "101 US pediatric deaths reported — 85% were unvaccinated. "
            "Dominant strain: H3N2 subclade K — antigenically drifted from the 2025-26 vaccine virus, "
            "reducing effectiveness but not eliminating protection against severe disease."
        ),
        "ca_situation": (
            "California peaked at 27.8% test positivity on January 13, 2026. "
            "As of March 9, 2026, positivity is ~14% — flu is still circulating statewide. "
            "1st California pediatric flu death confirmed for 2025-26 season. "
            "CDPH interim VE estimates: 33% overall, 39% in children, 22% in adults 65+. "
            "CDPH urges vaccination, early testing, and prompt antiviral treatment."
        ),

        "cdc_link": "https://www.cdc.gov/flu/index.htm",
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/Influenza.aspx",
        "ca_reporting_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Reportable-Disease-and-Conditions.aspx",
    },

    {
        "id": "pertussis",
        "name": "Pertussis (Whooping Cough)",
        "scientific_name": "Bordetella pertussis",
        "category": "Respiratory",
        "emoji": "😮‍💨",
        "color": "#ea580c",
        "severity": "Mild–Life-threatening (infants)",
        "vaccine_available": True,
        "reportable_ca": True,
        "last_updated": "March 2026",

        "at_a_glance": {
            "Transmission": "Airborne / Droplet",
            "Incubation": "5–10 days (up to 3 weeks)",
            "Contagious Period": "Start of symptoms through 3 weeks of coughing (or 5 days after antibiotics)",
            "Vaccine": "DTaP (children) / Tdap (adults, every pregnancy)",
        },

        "hero_stat": "1,915 California cases Jan–Sep 2025",
        "hero_context": "54% increase in infant cases vs 2024 · 97 infants under 4 months infected · Surging nationally",

        "overview": (
            "Pertussis, also known as whooping cough, is a highly contagious respiratory illness "
            "caused by the bacterium Bordetella pertussis. It is known for uncontrollable, violent "
            "coughing fits which often make it hard to breathe. After fits of many coughs, someone "
            "with pertussis often needs to take deep breaths which result in a characteristic 'whooping' sound. "
            "Pertussis can affect people of all ages but is most dangerous for infants under 1 year old "
            "who can develop life-threatening complications including apnea (stopped breathing). "
            "California is currently experiencing a major surge."
        ),

        "case_data": {
            "type": "bar_dual",
            "title": "Pertussis Cases — California vs United States",
            "ca_x": ["2019","2020","2021","2022","2023","2024","2025*"],
            "ca_y": [3321, 280, 195, 293, 644, 2100, 1915],
            "us_x": ["2019","2020","2021","2022","2023","2024"],
            "us_y": [18617, 6100, 2116, 3614, 7063, 35435],
            "note": "2025 CA data through September 30. US 2024: highest since 2014. Source: CDPH · CDC."
        },

        "symptoms_common": [
            "Stage 1 — Catarrhal (1–2 weeks): Runny nose, mild fever, mild cough — looks exactly like a cold",
            "Stage 2 — Paroxysmal (1–6 weeks): Sudden violent coughing fits of 5–10 or more rapid coughs",
            "High-pitched 'whoop' when breathing in after coughing fit (less common in infants)",
            "Vomiting during or after coughing fits",
            "Extreme fatigue after coughing fits — but appears well between fits",
            "Turning red or blue during coughing fits (infants)",
            "Stage 3 — Recovery: Cough improves over weeks — can last 2–3 months ('100-day cough')",
        ],
        "symptoms_severe": [
            "Apnea — pauses in breathing (infants — most dangerous sign)",
            "Cyanosis — turning blue from lack of oxygen (infants)",
            "Seizures",
            "Encephalopathy — brain inflammation (rare)",
            "Pneumonia — most common serious complication",
            "Rib fractures from severe coughing (adults)",
        ],
        "when_to_seek_care": (
            "CALL 911 immediately if an infant stops breathing, turns blue, or has violent coughing fits. "
            "Call your provider if anyone has a cough lasting more than 2 weeks — especially with vomiting after coughing."
        ),

        "transmission_routes": [
            "Respiratory droplets from coughing, sneezing, or breathing in close contact",
            "Direct contact with nose or throat secretions of an infected person",
            "Spread from teens and adults who have mild symptoms and don't know they're infected",
            "Spread from partially vaccinated individuals whose immunity has waned",
        ],
        "transmission_detail": (
            "Pertussis is one of the most contagious diseases known. People are contagious from the start "
            "of illness and for at least 2 weeks after coughing begins (or until 5 days of antibiotics are completed). "
            "Most infants are infected by household members — parents, siblings, caregivers — who don't realize "
            "they have pertussis. DTaP and Tdap immunity wanes in 3–5 years, leaving teens and adults susceptible."
        ),

        "high_risk_groups": [
            "Infants under 4 months — HIGHEST RISK (not yet fully vaccinated)",
            "Infants under 1 year — cannot complete DTaP series before full exposure risk",
            "Premature and low-birth-weight infants",
            "Teens and adults whose DTaP/Tdap immunity has waned (3–5 years)",
            "College students — last Tdap often at age 11–12, now unprotected",
            "Pregnant people — pass risk to newborn",
            "Anyone who will be around a newborn (unvaccinated household members)",
        ],

        "prevention": [
            "DTaP vaccine for children — 5 doses at 2, 4, 6, 15–18 months, 4–6 years",
            "Tdap booster for all preteens at 11–12 years",
            "Tdap for EVERY pregnancy (27–36 weeks) — protects newborn from birth",
            "Tdap for all adults who have never received it",
            "Tdap for anyone who will be around newborns — 'cocooning strategy'",
            "Wash hands frequently — especially before touching infants",
        ],

        "treatment": [
            "Antibiotics (azithromycin preferred, or clarithromycin, erythromycin, TMP-SMX)",
            "Most effective in Stage 1 — before the coughing fits start",
            "Antibiotics given in Stage 2 reduce contagiousness but may not shorten illness",
            "Hospitalization for infants under 1 year — close monitoring for apnea",
            "ICU admission and mechanical ventilation for severe infant cases",
            "Supportive care: small frequent meals, humidified air, rest",
        ],
        "treatment_note": (
            "Post-exposure prophylaxis (PEP): All household and close contacts of a confirmed case should "
            "receive antibiotics within 21 days of last exposure — regardless of vaccination status. "
            "This is especially critical for households with infants under 1 year."
        ),

        "immunization": {
            "why_important": (
                "Newborns are at highest risk for complications — they are too young to be fully vaccinated. "
                "Getting Tdap during pregnancy is the only way to protect your baby before birth. "
                "When given during pregnancy, Tdap is approximately 90% effective in preventing infant hospitalizations. "
                "Vaccines work very well at preventing severe pertussis, but protection wanes over time. "
                "It is important that children, adolescents, and adults stay up to date on their vaccines. "
                "In 2024, California saw a 500% increase in cases vs 2023 — almost entirely preventable with timely vaccination. "
                "US 2024: 35,435 cases — highest since 2014."
            ),
            "schedules": [
                {
                    "group": "👶 Babies and Children — DTaP",
                    "color": "#ea580c",
                    "doses": "5 doses",
                    "schedule": "2 months · 4 months · 6 months · 15–18 months · 4–6 years",
                    "effectiveness": "97% after 5-dose series",
                    "notes": "Children need all 5 doses to be fully protected. Required for kindergarten and middle school entry in California. Never delay — each dose adds critical protection.",
                },
                {
                    "group": "🧒 Preteens and Teens — Tdap booster",
                    "color": "#c2410c",
                    "doses": "1 dose",
                    "schedule": "11 years and older (required for 7th grade in California)",
                    "effectiveness": "80–90% for first 2–3 years, then wanes",
                    "notes": "All preteens 11 years and older should receive a dose of Tdap. College students vaccinated at age 11–12 are likely no longer protected.",
                },
                {
                    "group": "🧑 Adults — Tdap (if never received)",
                    "color": "#9a3412",
                    "doses": "At least 1 dose of Tdap",
                    "schedule": "Any time, especially before contact with newborns",
                    "effectiveness": "Reduces severity and community transmission",
                    "notes": "Adults should receive at least one dose of Tdap. Tdap covers tetanus, diphtheria, AND pertussis. Ask your provider if you have had Tdap vs just Td.",
                },
                {
                    "group": "🤱 Pregnant People — Tdap (EVERY pregnancy)",
                    "color": "#7c2d12",
                    "doses": "1 dose EVERY pregnancy",
                    "schedule": "Earliest opportunity in the 3rd trimester (27–36 weeks)",
                    "effectiveness": "~90% effective at preventing infant hospitalization",
                    "notes": "Recommended at the earliest opportunity in the 3rd trimester of EVERY pregnancy — even if vaccinated before. Vaccination during pregnancy passes protective antibodies to the baby before birth.",
                },
            ],
            "pep_detail": {
                "title": "Post-Exposure Prophylaxis (PEP) — CDPH Protocol",
                "indication": "All household contacts AND close contacts of a confirmed pertussis case, within 21 days of last exposure. Give regardless of vaccination status.",
                "first_line": "Azithromycin (preferred — fewer GI side effects, shorter course)",
                "adult_dose": "Adults: 500mg on Day 1, then 250mg on Days 2–5 (5 days total)",
                "child_dose": "Children ≥6 months: 10mg/kg on Day 1 (max 500mg), then 5mg/kg Days 2–5 (max 250mg)",
                "infant_dose": "Infants <1 month: Azithromycin 10mg/kg/day for 5 days (erythromycin associated with infantile hypertrophic pyloric stenosis — avoid)",
                "alternative": "TMP-SMX (160/800mg) twice daily for 14 days if azithromycin contraindicated. Not for infants <2 months or pregnant people near term.",
                "timing": "Start PEP as soon as possible. Effective if started within 21 days of last exposure.",
                "reporting": "All pertussis cases must be reported to the local health department within 1 working day of diagnosis.",
            },
            "where_to_get": (
                "Tdap is available at your doctor's office, most pharmacies (Walgreens, CVS, Rite Aid, Costco, Target), "
                "and county health departments. Schedule at MyTurn.ca.gov. "
                "Most insurance including Medi-Cal covers Tdap at no cost."
            ),
        },

        "whooping_cough_video": "https://www.youtube.com/embed/DB70izafC1Y",

        "case_data": {
            "type": "bar_dual",
            "title": "Pertussis Cases — California vs United States",
            "ca_x": ["2019","2020","2021","2022","2023","2024","2025*"],
            "ca_y": [3321, 280, 195, 293, 644, 2100, 1915],
            "us_x": ["2019","2020","2021","2022","2023","2024"],
            "us_y": [18617, 6100, 2116, 3614, 7063, 35435],
            "color": "#ea580c",
            "note": "2025 CA data through September 30. US 2024: highest since 2014. Source: CDPH · CDC."
        },
        "ca_cases_data": {
            "years": ["2019","2020","2021","2022","2023","2024","2025*"],
            "cases": [3321, 280, 195, 293, 644, 2100, 1915],
            "note": "2025 data through September 30. Source: CDPH Pertussis Surveillance."
        },
        "us_cases_data": {
            "years": ["2019","2020","2021","2022","2023","2024"],
            "cases": [18617, 6100, 2116, 3614, 7063, 35435],
        },

        "current_situation": (
            "Pertussis is surging nationally and in California. "
            "US 2024: 35,435 cases — more than 6x the 2023 total and highest since 2014. "
            "Pertussis follows a 3–5 year epidemic cycle — we are in a surge year. "
            "Cases peaked in November 2024 nationally but remain elevated into 2025."
        ),
        "ca_situation": (
            "California 2025 (Jan–Sep): 1,915 cases. "
            "Infant cases under 4 months INCREASED 54% vs same period in 2024 (97 vs 63 cases). "
            "Northern and Central California regions show elevated activity. "
            "Sacramento County 2025: 70+ cases, already surpassing all of 2024. "
            "Alameda County: 44% of 2025 cases in teens aged 14–18 — immunity waning. "
            "CDPH health alert issued January 3, 2025 urging Tdap vaccination."
        ),

        "cdc_link": "https://www.cdc.gov/pertussis/index.html",
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/pages/immunization/pertussis.aspx",
        "ca_reporting_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Reportable-Disease-and-Conditions.aspx",
    },

    {
        "id": "rsv",
        "name": "RSV",
        "scientific_name": "Respiratory Syncytial Virus",
        "category": "Respiratory",
        "emoji": "👶",
        "color": "#0891b2",
        "severity": "Mild–Severe",
        "vaccine_available": True,
        "reportable_ca": False,
        "last_updated": "March 2026",

        "at_a_glance": {
            "Transmission": "Direct contact / Droplet",
            "Incubation": "4–6 days",
            "Contagious Period": "3–8 days (up to 4 weeks in infants)",
            "Vaccine": "Monoclonal Ab (infants) · Maternal vaccine · Adult vaccine 50+",
        },

        "hero_stat": "#1 cause of infant hospitalization in the US",
        "hero_context": "100,000–160,000 adult 65+ hospitalizations annually · CDPH extended nirsevimab through April 30, 2026",

        "overview": (
            "Respiratory Syncytial Virus (RSV) is a common respiratory virus that usually causes mild, "
            "cold-like symptoms in healthy adults and older children. Most people recover in 1–2 weeks. "
            "However, RSV can be serious — especially for infants and older adults. "
            "RSV is the most common cause of bronchiolitis and pneumonia in children under 1 year "
            "and the #1 cause of infant hospitalization in the United States. "
            "New prevention tools available since 2023 have transformed RSV prevention."
        ),

        "case_data": {
            "type": "line",
            "title": "CA RSV Test Positivity — 2025-26 Season (CDPH Sentinel Labs)",
            "x": ["Oct","Nov W1","Nov W4","Dec W1","Dec W4","Jan W1","Jan W4","Feb","Mar"],
            "y": [2.1, 3.8, 5.1, 7.4, 8.9, 9.1, 7.2, 5.8, 3.1],
            "color": "#0891b2",
            "note": "Source: CDPH Sentinel Clinical Laboratories. Elevated threshold: 5%."
        },

        "symptoms_common": [
            "Runny nose",
            "Decrease in appetite",
            "Coughing",
            "Sneezing",
            "Fever",
            "Wheezing (high-pitched breathing sound)",
            "In very young infants: irritability, decreased activity, poor feeding",
        ],
        "symptoms_severe": [
            "Short, shallow, rapid breathing",
            "Belly breathing (stomach sucks in with each breath — 'retractions')",
            "Bluish color of skin — especially lips and fingernails (cyanosis)",
            "Significantly decreased activity and alertness",
            "Refusing to eat or drink",
            "Apnea — pauses in breathing (especially premature infants)",
        ],
        "when_to_seek_care": (
            "Go to the ER IMMEDIATELY if infant has difficulty breathing, turns bluish, stops breathing, or is unresponsive. "
            "Call your provider if infant under 3 months has any fever."
        ),

        "transmission_routes": [
            "Direct contact with nasal or oral secretions of an infected person",
            "Touching contaminated surfaces then touching face — RSV survives on surfaces up to 6 hours",
            "Respiratory droplets from coughing and sneezing (within 6 feet)",
            "Infants in daycare and older siblings are common sources of household transmission",
        ],
        "transmission_detail": (
            "RSV spreads very easily through direct contact and surface contamination. "
            "Adults and older children typically have mild cold symptoms but can unknowingly spread "
            "RSV to high-risk infants. The virus can survive on countertops for up to 6 hours "
            "and on hands for about 30 minutes."
        ),

        "high_risk_groups": [
            "Premature infants (born before 35 weeks) — HIGHEST RISK",
            "Infants under 6 months — especially under 3 months",
            "Children under 2 with chronic lung disease or congenital heart disease",
            "Children with weakened immune systems",
            "American Indian and Alaska Native children (higher hospitalization rates)",
            "Adults 65 and older",
            "Adults with chronic heart or lung disease",
            "Immunocompromised adults",
        ],

        "prevention": [
            "Nirsevimab (Beyfortus) for infants <8 months — 1 dose, covers full season",
            "Clesrovimab (Enflonsia) for infants <8 months — NEW 2025 alternative",
            "Abrysvo maternal vaccine at 32–36 weeks — protects newborn before birth",
            "RSV vaccine for adults 75+ — 1 dose only, do not repeat",
            "RSV vaccine for adults 50–74 at increased risk — 1 dose (ACIP June 2025)",
            "Wash hands frequently with soap and water for 20 seconds",
            "Avoid close contact with sick people",
            "Do not smoke around infants — smoking dramatically increases RSV severity",
        ],

        "treatment": [
            "No specific antiviral treatment for RSV — management is supportive",
            "For mild cases: manage fever, ensure adequate fluid intake, nasal saline drops",
            "For moderate-severe: hospitalization with supplemental oxygen therapy",
            "High-flow nasal cannula or mechanical ventilation for severe respiratory failure",
        ],
        "treatment_note": (
            "There is no specific antiviral treatment for RSV. "
            "Prevention through nirsevimab and vaccination is far more effective than treatment."
        ),

        "immunization": {
            "why_important": (
                "RSV is the #1 cause of infant hospitalization in the US — yet highly effective prevention "
                "tools are now available. Despite nirsevimab being available since 2023-24, only 29% of "
                "infants were protected in that first season. Uptake is improving but many infants remain unprotected. "
                "Adults 65+ face 100,000–160,000 hospitalizations from RSV annually. "
                "These are all preventable with the right tools at the right time."
            ),
            "schedules": [
                {
                    "group": "Nirsevimab (Beyfortus) — Infants <8 months",
                    "color": "#0891b2",
                    "type": "Monoclonal antibody (NOT a vaccine)",
                    "doses": "1 dose",
                    "schedule": "October–March RSV season. Within 1 week of birth if born Oct–Mar. Before season if born Apr–Sep. Extended through April 30, 2026 per CDPH.",
                    "effectiveness": "80–90% against RSV hospitalization (real-world meta-analysis, 7.6 million people)",
                    "dose_size": "50mg if <5kg · 100mg if ≥5kg",
                    "notes": "Monoclonal antibody — provides immediate passive protection. Does NOT activate the immune system. Protects for the current RSV season only.",
                },
                {
                    "group": "Clesrovimab (Enflonsia) — Infants <8 months [NEW 2025]",
                    "color": "#0e7490",
                    "type": "Monoclonal antibody (NOT a vaccine)",
                    "doses": "1 dose",
                    "schedule": "October–March. ACIP August 4, 2025 — no preference between nirsevimab and clesrovimab.",
                    "effectiveness": "Similar effectiveness to nirsevimab based on Phase 3 trials",
                    "dose_size": "300mg regardless of weight",
                    "notes": "NEW for 2025-26 season. Only for infants <8 months. NOT approved for second RSV season. NOT approved for toddlers 8-19 months.",
                },
                {
                    "group": "Nirsevimab — High-risk toddlers 8–19 months",
                    "color": "#155e75",
                    "type": "Monoclonal antibody",
                    "doses": "1 dose (200mg as 2×100mg injections)",
                    "schedule": "Before or at start of second RSV season",
                    "effectiveness": "Effective in high-risk groups",
                    "dose_size": "200mg (given as two 100mg injections)",
                    "notes": "Only for: premature infants with chronic lung disease, severe immunocompromised, severe cystic fibrosis, American Indian/Alaska Native children. Clesrovimab NOT approved for this age group.",
                },
                {
                    "group": "Abrysvo — Maternal RSV Vaccine (Pfizer)",
                    "color": "#0891b2",
                    "type": "Vaccine — RSV prefusion F protein",
                    "doses": "1 dose per pregnancy only (never repeat)",
                    "schedule": "32–36 weeks gestation · September 1 – January 31 only",
                    "effectiveness": "68% against RSV hospitalization in first 3 months · 57% at 6 months",
                    "dose_size": "Single 0.5mL injection",
                    "notes": "Do NOT repeat in subsequent pregnancies. Infants of vaccinated mothers generally do not need nirsevimab. If infant born within 14 days of maternal vaccine, give nirsevimab anyway (antibodies may not have fully transferred).",
                },
                {
                    "group": "RSV Vaccine — Adults 75+",
                    "color": "#0891b2",
                    "type": "Vaccine (choose any available brand)",
                    "doses": "1 dose ONLY — never repeat",
                    "schedule": "Any time of year. Once only — not annual.",
                    "effectiveness": "~80% against RSV hospitalization (real-world data)",
                    "dose_size": "0.5mL injection",
                    "notes": "Three options: Arexvy (GSK), Abrysvo (Pfizer), or mResvia (Moderna). Get whichever is available. If you already received a dose, do NOT get another regardless of brand.",
                },
                {
                    "group": "RSV Vaccine — Adults 50–74 at increased risk",
                    "color": "#155e75",
                    "type": "Vaccine",
                    "doses": "1 dose",
                    "schedule": "ACIP recommendation June 2025. Any time of year.",
                    "effectiveness": "~80% against RSV hospitalization",
                    "dose_size": "0.5mL injection",
                    "notes": "Increased risk = chronic lung disease (COPD, asthma), heart failure, immunocompromised, diabetes, severe obesity, nursing home residents. Talk to your provider.",
                },
            ],
            "post_exposure": None,
            "where_to_get": (
                "Nirsevimab/Clesrovimab: Ask your pediatrician or birthing hospital. Covered by VFC for eligible infants. "
                "Maternal vaccine: Ask your OB/GYN or midwife. Covered by most insurance. "
                "Adult RSV vaccine: Available at pharmacies and doctors' offices. Covered by Medicare Part D and most insurance. "
                "Schedule at MyTurn.ca.gov. Extended availability through April 30, 2026 per CDPH."
            ),
        },

        "case_data": {
            "type": "line",
            "title": "CA RSV Test Positivity — 2025-26 Season (CDPH Sentinel Labs)",
            "x": ["Oct","Nov W1","Nov W4","Dec W1","Dec W4","Jan W1","Jan W4","Feb","Mar"],
            "y": [2.1, 3.8, 5.1, 7.4, 8.9, 9.1, 7.2, 5.8, 3.1],
            "color": "#0891b2",
            "note": "Source: CDPH Sentinel Clinical Laboratories. Elevated threshold: 5%."
        },
        "ca_cases_data": {
            "years": ["Oct","Nov W1","Nov W4","Dec W1","Dec W4","Jan W1","Jan W4","Feb","Mar"],
            "cases": [2.1, 3.8, 5.1, 7.4, 8.9, 9.1, 7.2, 5.8, 3.1],
            "note": "CA RSV test positivity 2025-26 season (CDPH Sentinel Labs)"
        },

        "current_situation": (
            "RSV activity remains elevated in California as of March 2026. "
            "CDPH extended nirsevimab recommendation through April 30, 2026 for all eligible infants. "
            "RSV causes ~177,000 hospitalizations annually in US adults 65+ and is the "
            "#1 cause of infant hospitalization in the United States. "
            "New for 2025-26: clesrovimab (Enflonsia) now available as alternative to nirsevimab for infants. "
            "RSV vaccine expanded to adults 50–74 at increased risk (ACIP June 2025)."
        ),
        "ca_situation": (
            "California RSV peaked at 9.1% test positivity in December 2025. "
            "As of March 2026, positivity is ~3.1% — declining but still above baseline in some regions. "
            "CDPH extended nirsevimab or clesrovimab recommendation through April 30, 2026. "
            "Most insurance covers RSV immunization through April 2026."
        ),

        "cdc_link": "https://www.cdc.gov/rsv/index.html",
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/rsv.aspx",
        "ca_reporting_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Reportable-Disease-and-Conditions.aspx",
    },

    {
        "id": "measles",
        "name": "Measles",
        "scientific_name": "Measles morbillivirus",
        "category": "Respiratory",
        "emoji": "🔴",
        "color": "#dc2626",
        "severity": "Severe",
        "vaccine_available": True,
        "reportable_ca": True,
        "last_updated": "March 2026",

        "at_a_glance": {
            "Transmission": "Airborne (most contagious disease known)",
            "Incubation": "7–21 days (average 10–12 days)",
            "Contagious Period": "4 days before rash to 4 days after rash appears",
            "Vaccine": "MMR — 97% effective after 2 doses",
        },

        "hero_stat": "1,362 US cases in 2026 (through March 12)",
        "hero_context": "Largest outbreak in 30 years · 31 states · 94% cases unvaccinated · 3 deaths",

        "overview": (
            "Measles is a highly contagious viral disease that can cause serious illness and death. "
            "It spreads through the air when an infected person coughs, sneezes, or breathes. "
            "The virus can remain infectious in the air for up to 2 hours after an infected person leaves a room. "
            "Measles was declared eliminated in the US in 2000, but outbreaks occur when vaccination rates drop. "
            "The US is currently experiencing its largest outbreak in 30 years. "
            "The MMR vaccine is 97% effective and is the only reliable protection."
        ),

        "case_data": {
            "type": "bar",
            "title": "California Confirmed Measles Cases by Year (CDPH)",
            "x": ["2019","2020","2021","2022","2023","2024","2025","2026*"],
            "y": [73, 5, 3, 8, 4, 12, 25, 29],
            "color": "#dc2626",
            "note": "2026 data through March 16. Source: CDPH Immunization Branch."
        },

        "ca_county_cases_2026": {
            "Shasta": 8,
            "Riverside": 4,
            "Los Angeles": 3,
            "Orange": 2,
            "Sacramento": 4,
            "Placer": 4,
            "Contra Costa": 1,
            "Napa": 1,
            "San Bernardino": 2,
        },

        "symptoms_common": [
            "High fever (may spike to 104°F / 40°C)",
            "Cough",
            "Runny nose (coryza)",
            "Red, watery eyes (conjunctivitis)",
            "Koplik spots — tiny white spots inside the mouth (unique to measles, appear 2–3 days before rash)",
            "Flat red rash starting on face then spreading to neck, trunk, arms, legs",
            "Rash lasts 5–6 days",
        ],
        "symptoms_severe": [
            "Pneumonia — occurs in 1 in 20 children with measles",
            "Brain inflammation (encephalitis) — 1 in 1,000 cases",
            "Death — 1–2 per 1,000 cases in the US",
            "Subacute sclerosing panencephalitis (SSPE) — fatal brain disease years later",
            "Blindness",
            "Severe diarrhea and dehydration",
        ],
        "when_to_seek_care": "Contact your provider IMMEDIATELY if you suspect measles exposure or develop symptoms. Call ahead before going to a clinic to prevent spread.",

        "transmission_routes": [
            "Airborne — virus travels through the air in tiny droplets",
            "Direct contact with infected nasal or throat secretions",
            "Virus survives in the air and on surfaces for up to 2 hours after infected person leaves",
            "One infected person can infect 9 out of 10 unvaccinated contacts",
        ],
        "transmission_detail": (
            "Measles is the most contagious infectious disease known — more contagious than COVID-19, flu, or Ebola. "
            "The virus can linger in the air of a room for up to 2 hours after an infected person has left. "
            "A person is contagious 4 days before the rash appears, meaning they spread measles before they know they're sick."
        ),

        "high_risk_groups": [
            "Unvaccinated infants and young children — HIGHEST RISK",
            "Unvaccinated adults",
            "Pregnant people (risk of miscarriage, premature birth)",
            "Immunocompromised individuals",
            "Infants under 12 months (too young for MMR vaccine)",
            "Travelers to areas with active outbreaks",
        ],

        "prevention": [
            "MMR vaccine — 2 doses provide 97% protection",
            "1st dose at 12–15 months; 2nd dose at 4–6 years",
            "Infants 6–11 months traveling: 1 early MMR dose before travel",
            "Adults born after 1957 with no evidence of immunity: 1–2 MMR doses",
            "Post-exposure prophylaxis: MMR within 72 hours OR immune globulin within 6 days",
            "Isolate immediately if measles is suspected — call ahead before going to clinic",
        ],

        "treatment": [
            "No specific antiviral treatment for measles",
            "Vitamin A supplementation — reduces severity and mortality especially in children",
            "Supportive care: rest, fluids, fever reducers",
            "Treat complications as they arise (antibiotics for bacterial pneumonia)",
            "Isolation for 4 days after rash onset",
            "Hospital care for severe cases",
        ],
        "treatment_note": "There is no antiviral treatment for measles. Prevention through MMR vaccination is the only effective strategy.",

        "immunization": {
            "why_important": (
                "Measles can be very serious, especially in unvaccinated young children and pregnant people. "
                "Measles can cause pneumonia, encephalitis (brain swelling), hospitalization, and sometimes death. "
                "MMR vaccines are our best defense against measles and its complications. "
                "Usually, high levels of immunity in the general population limit measles outbreaks. "
                "However, measles spreads in communities with lower vaccination coverage. "
                "Two doses of MMR vaccine are approximately 97% effective. "
                "The current US outbreak (1,362 cases in 2026 through March) is happening almost entirely "
                "in unvaccinated or incompletely vaccinated people — 94% of cases had no or unknown vaccination."
            ),
            "schedules": [
                {
                    "group": "👶 Children — Standard Schedule",
                    "color": "#dc2626",
                    "doses": "2 doses",
                    "schedule": "Dose 1: 12 months of age · Dose 2: 4–6 years",
                    "effectiveness": "97% after 2 doses · 93% after 1 dose",
                    "notes": "Required for California school entry. Older children, adolescents, and adults without documented doses of MMR vaccine should also get vaccinated. Talk to your healthcare provider or visit MyTurn.ca.gov.",
                },
                {
                    "group": "✈️ Travel — International",
                    "color": "#b91c1c",
                    "doses": "Ensure up to date before travel",
                    "schedule": "It takes your body 2–3 weeks after vaccination to get the most protection.",
                    "effectiveness": "97% after 2 doses",
                    "notes": "Babies 6–11 months of age: 1 dose of MMR before international travel. Everyone 12 months and older: ensure 2 doses at least 28 days apart. Plan vaccination 2–3 weeks before departure.",
                },
                {
                    "group": "🇺🇸 Travel — Domestic Outbreak Areas",
                    "color": "#7f1d1d",
                    "doses": "Consult healthcare provider",
                    "schedule": "Before travel to US measles outbreak areas",
                    "effectiveness": "97% after 2 doses",
                    "notes": "Consult with a healthcare provider about following immunization recommendations for international travel when visiting domestic outbreak areas. Current outbreak: active in 31 states.",
                },
                {
                    "group": "🚨 Post-Exposure Prophylaxis (PEP)",
                    "color": "#dc2626",
                    "doses": "MMR vaccine OR Immune Globulin",
                    "schedule": "MMR within 72 hours · IG within 6 days of exposure",
                    "effectiveness": "MMR PEP effective if given within 72 hours of exposure",
                    "notes": "Non-immune people should quarantine from day 5 after first exposure through day 21 after last exposure. Contact your local health department immediately after known exposure.",
                },
            ],
            "post_exposure": (
                "MMR vaccine: Give within 72 hours of exposure. "
                "Immune globulin (IG): Give within 6 days for high-risk groups "
                "(infants <12 months, pregnant people without immunity, severely immunocompromised). "
                "Quarantine for unvaccinated contacts: days 5–21 after exposure."
            ),
            "where_to_get": (
                "MMR vaccine is available at your doctor's office, pharmacies, and county health departments. "
                "Talk to your healthcare provider or visit MyTurn.ca.gov to make a vaccine appointment. "
                "Unsure if you're vaccinated? Check your CA Digital Vaccine Record (DVR) at "
                "myvaccinerecord.cdph.ca.gov or ask your healthcare provider. If no records exist — get vaccinated."
            ),
        },

        "current_situation": (
            "The US is experiencing its largest measles outbreak in 30 years. "
            "As of March 12, 2026: 1,362 confirmed cases across 31 states. "
            "South Carolina epicenter: 997+ cases in a religious community with low vaccination rates. "
            "3 deaths confirmed — 2 children in Texas, 1 adult in New Mexico. "
            "94% of cases were unvaccinated or had unknown vaccination status. "
            "14 separate outbreaks reported in 2026. Full year 2025: 2,284 US cases — a 30-year record."
        ),
        "ca_situation": (
            "California: 29 confirmed measles cases as of March 16, 2026 (CDPH). "
            "Three separate outbreaks in 2026: (1) Shasta County — 8 cases, state's first outbreak since 2020. "
            "(2) Riverside/LA/San Bernardino/Orange Counties — linked to travel. "
            "(3) Sacramento/Placer Counties — imported from SC outbreak, spread to unvaccinated children in educational setting. "
            "96% of CA 2026 cases were unvaccinated or had unknown vaccination status. "
            "CA maintains >95% kindergarten MMR coverage but pockets of low coverage allow outbreaks. "
            "Providers must report suspected cases within 1 hour to local health department."
        ),

        "cdc_link": "https://www.cdc.gov/measles/index.html",
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/measles.aspx",
        "ca_reporting_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Reportable-Disease-and-Conditions.aspx",
    },

    {
        "id": "tuberculosis",
        "name": "Tuberculosis (TB)",
        "scientific_name": "Mycobacterium tuberculosis",
        "category": "Respiratory",
        "emoji": "🫁",
        "color": "#7c3aed",
        "severity": "Severe (if untreated)",
        "vaccine_available": True,
        "reportable_ca": True,
        "last_updated": "March 2026",

        "at_a_glance": {
            "Transmission": "Airborne",
            "Incubation": "2–12 weeks (latent TB can last years)",
            "Contagious Period": "Until treated with antibiotics for 2–3 weeks",
            "Vaccine": "BCG (limited US use — mainly high-burden countries)",
        },

        "hero_stat": "~8,300 TB cases reported in the US annually",
        "hero_context": "California reports the highest number of TB cases of any US state",

        "overview": (
            "Tuberculosis (TB) is a serious bacterial infection caused by Mycobacterium tuberculosis "
            "that mainly affects the lungs. TB is spread through the air from person to person. "
            "TB bacteria are put into the air when a person with TB disease of the lungs or throat coughs, "
            "speaks, or sings. There are two forms: latent TB infection (LTBI — no symptoms, not contagious) "
            "and active TB disease (symptoms present, contagious). "
            "California has the highest TB burden of any US state. TB is curable with appropriate treatment."
        ),

        "case_data": {
            "type": "bar",
            "title": "US TB Cases by Year (CDC)",
            "x": ["2019","2020","2021","2022","2023","2024"],
            "y": [8916, 7163, 7882, 8300, 8350, 8300],
            "color": "#7c3aed",
            "note": "Source: CDC TB Surveillance. COVID-19 reduced cases in 2020 but rates rebounded."
        },

        "symptoms_common": [
            "Persistent cough lasting 3 weeks or longer",
            "Coughing up blood or mucus",
            "Chest pain",
            "Weakness or fatigue",
            "Unintentional weight loss",
            "Night sweats",
            "Chills and fever",
            "Loss of appetite",
        ],
        "symptoms_severe": [
            "Coughing up large amounts of blood",
            "Severe chest pain and shortness of breath",
            "TB meningitis — headache, stiff neck, confusion",
            "TB affecting spine, kidneys, or other organs (extrapulmonary TB)",
        ],
        "when_to_seek_care": "See a provider if you have a cough lasting more than 3 weeks, especially with fever, night sweats, or weight loss. TB is curable — early treatment is essential.",

        "transmission_routes": [
            "Airborne — breathing in TB bacteria released by an infected person",
            "Prolonged close contact with an active TB case (household, workplace)",
            "NOT spread by shaking hands, sharing food, touching surfaces, or casual contact",
        ],
        "transmission_detail": (
            "TB spreads through the air when a person with active TB disease coughs, speaks, sings, or sneezes. "
            "Only people with active TB disease (not latent infection) are contagious. "
            "Prolonged exposure in enclosed spaces carries the highest risk. "
            "TB is NOT spread through brief, casual contact."
        ),

        "high_risk_groups": [
            "People born in or who have traveled to countries where TB is common",
            "People living in crowded conditions (shelters, prisons, nursing homes)",
            "HIV-positive individuals — 20x higher risk of TB progression",
            "People with diabetes, kidney disease, or other chronic conditions",
            "Healthcare workers",
            "People who use tobacco or drugs",
            "Children under 5 who have been exposed to TB",
        ],

        "prevention": [
            "BCG vaccine — given in countries with high TB burden (limited use in US)",
            "Test for TB infection if at risk — tuberculin skin test (TST) or blood test (IGRA)",
            "Treat latent TB infection (LTBI) to prevent active TB disease",
            "Complete full course of treatment — never skip doses",
            "Ventilate indoor spaces where TB cases may occur",
            "N95 respirator for healthcare workers caring for TB patients",
            "Report TB cases immediately to local health department",
        ],

        "treatment": [
            "Active TB: 4-drug regimen (RIPE: Rifampin, Isoniazid, Pyrazinamide, Ethambutol)",
            "Treatment duration: minimum 6 months — often 9 months",
            "Directly Observed Therapy (DOT) — health worker watches each dose",
            "Latent TB: 12 weekly doses of Rifapentine + Isoniazid (preferred shorter regimen)",
            "Drug-resistant TB: longer treatment with second-line drugs",
            "Never stop treatment early — leads to drug resistance",
        ],
        "treatment_note": "TB is curable but requires completing the full course of treatment — even when feeling better. Stopping early leads to drug-resistant TB which is much harder to treat.",

        "current_situation": (
            "TB remains a significant public health concern in the United States. "
            "Approximately 8,300 TB cases are reported annually. "
            "Drug-resistant TB is a growing global concern. "
            "The US has made progress in reducing TB rates but disparities remain."
        ),
        "ca_situation": (
            "California consistently reports the highest number of TB cases of any US state. "
            "Most cases occur in people born outside the US. "
            "San Benito County Health actively conducts TB surveillance and case management. "
            "All TB cases in California must be reported to the local health department within 1 working day."
        ),

        "cdc_link": "https://www.cdc.gov/tb/index.html",
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/tuberculosis.aspx",
        "ca_reporting_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Reportable-Disease-and-Conditions.aspx",
    },

    # ══════════════════════════════════════
    # VACCINE-PREVENTABLE DISEASES
    # ══════════════════════════════════════

    {
        "id": "hepatitis_a",
        "name": "Hepatitis A",
        "scientific_name": "Hepatitis A virus (HAV)",
        "category": "Vaccine-Preventable",
        "emoji": "🟡",
        "color": "#ca8a04",
        "severity": "Mild–Severe",
        "vaccine_available": True,
        "reportable_ca": True,
        "last_updated": "March 2026",

        "at_a_glance": {
            "Transmission": "Fecal-oral (contaminated food/water)",
            "Incubation": "15–50 days (average 28 days)",
            "Contagious Period": "2 weeks before to 1 week after jaundice onset",
            "Vaccine": "HepA vaccine — 94% effective, 2 doses",
        },

        "hero_stat": "~2,500 hepatitis A cases reported in the US annually",
        "hero_context": "Outbreaks linked to contaminated food and person-to-person spread among unvaccinated people",

        "overview": (
            "Hepatitis A is a highly contagious liver infection caused by the hepatitis A virus (HAV). "
            "It spreads primarily through contaminated food and water or close contact with an infected person. "
            "Unlike hepatitis B and C, hepatitis A does not become chronic. "
            "Most people recover completely within a few weeks to months. "
            "The hepatitis A vaccine is safe, highly effective, and provides long-lasting protection."
        ),

        "case_data": {
            "type": "bar",
            "title": "US Hepatitis A Cases by Year (CDC)",
            "x": ["2015","2016","2017","2018","2019","2020","2021","2022","2023"],
            "y": [1390, 2007, 3366, 12474, 18846, 18306, 14176, 9935, 3900],
            "color": "#ca8a04",
            "note": "Source: CDC. The 2017-2020 surge was driven by outbreaks among people experiencing homelessness and people who use drugs."
        },

        "symptoms_common": [
            "Fatigue",
            "Sudden nausea and vomiting",
            "Abdominal pain or discomfort",
            "Loss of appetite",
            "Low-grade fever",
            "Dark urine",
            "Clay-colored stool",
            "Joint pain",
            "Jaundice — yellowing of skin and whites of eyes",
        ],
        "symptoms_severe": [
            "Acute liver failure (rare — more common in adults 50+)",
            "Prolonged illness lasting months",
            "Relapsing hepatitis A (returns after initial recovery)",
        ],
        "when_to_seek_care": "See a provider if you develop jaundice, severe abdominal pain, or have known exposure to hepatitis A.",

        "transmission_routes": [
            "Eating contaminated food (shellfish, produce, undercooked foods)",
            "Drinking contaminated water",
            "Close contact with infected person — household, sexual contact",
            "Touching contaminated surfaces then mouth",
        ],
        "transmission_detail": (
            "Hepatitis A spreads through the fecal-oral route — when tiny amounts of feces from an infected person "
            "enter another person's mouth. This can happen through contaminated food, water, or direct contact. "
            "People are most contagious 2 weeks before symptoms appear."
        ),

        "high_risk_groups": [
            "Travelers to countries with high hepatitis A rates",
            "People who use injection or non-injection drugs",
            "Men who have sex with men",
            "People experiencing homelessness",
            "People with chronic liver disease",
            "People with clotting factor disorders",
            "Close contacts of infected individuals",
        ],

        "prevention": [
            "Hepatitis A vaccine — 2 doses, 6–18 months apart (94% effective)",
            "Recommended for all children at age 12–23 months",
            "Recommended for travelers to endemic countries",
            "Wash hands thoroughly after using the bathroom and before handling food",
            "Drink safe water — avoid tap water in high-risk areas",
            "Avoid raw shellfish in outbreak areas",
            "Post-exposure prophylaxis: vaccine or immune globulin within 2 weeks of exposure",
        ],

        "treatment": [
            "No specific antiviral treatment",
            "Supportive care: rest, adequate nutrition, fluids",
            "Avoid alcohol during illness",
            "Avoid medications processed by the liver (discuss with provider)",
            "Hospitalization for severe cases",
        ],
        "treatment_note": "Most people recover fully from hepatitis A without specific treatment. However, recovery can take weeks to months. Avoid alcohol entirely during recovery.",

        "immunization": {
            "why_important": (
                "Hepatitis A vaccine is one of the most effective vaccines available — 94% effective after 2 doses. "
                "The US experienced a massive hepatitis A outbreak from 2016-2020 with 37,000+ cases, "
                "largely among people experiencing homelessness and people who use drugs — groups with low vaccination rates. "
                "International travel remains a major risk factor. Vaccination provides lifelong protection."
            ),
            "schedules": [
                {
                    "group": "Children — Routine",
                    "color": "#ca8a04",
                    "doses": "2 doses",
                    "schedule": "Dose 1: 12–23 months · Dose 2: 6–18 months after Dose 1",
                    "effectiveness": "94–99% after 2 doses",
                    "notes": "Required for California school entry. Single dose provides ~95% protection — 2 doses for long-term immunity.",
                },
                {
                    "group": "Adults — Unvaccinated or at risk",
                    "color": "#92400e",
                    "doses": "2 doses",
                    "schedule": "Any time · Doses given 6–18 months apart",
                    "effectiveness": "94–99% after 2 doses",
                    "notes": "Strongly recommended for travelers to endemic countries, people who use drugs, people experiencing homelessness, and those with chronic liver disease.",
                },
                {
                    "group": "Travelers — Pre-travel",
                    "color": "#b45309",
                    "doses": "1 dose before travel (2nd dose for long-term protection)",
                    "schedule": "At least 2 weeks before departure",
                    "effectiveness": "1 dose provides immediate protection for travel",
                    "notes": "High-risk destinations: Mexico, Central/South America, Africa, Asia, Eastern Europe. Even 1 dose before travel provides significant protection.",
                },
                {
                    "group": "Post-Exposure Prophylaxis",
                    "color": "#ca8a04",
                    "doses": "1 dose vaccine OR immune globulin (IG)",
                    "schedule": "Within 2 weeks of exposure",
                    "effectiveness": "Vaccine: ~85% if given <2 weeks after exposure · IG: >85%",
                    "notes": "Healthy people 1–40 years: vaccine preferred. Immunocompromised, chronic liver disease, <1 year, >40 years: IG preferred. Contact health department for outbreak response.",
                },
            ],
            "post_exposure": (
                "Post-exposure prophylaxis (PEP): Give HepA vaccine OR immune globulin within 2 weeks of exposure. "
                "Vaccine preferred for healthy people ages 1–40. "
                "Immune globulin (0.1mL/kg IM) preferred for: infants <12 months, immunocompromised, chronic liver disease, and adults >40 years."
            ),
            "where_to_get": (
                "Available at your doctor's office, pharmacies, and county health departments. "
                "Schedule at MyTurn.ca.gov. Covered by most insurance including Medi-Cal. "
                "Free through county health departments for high-risk populations."
            ),
        },

        "current_situation": (
            "Hepatitis A outbreaks continue to occur in the United States, "
            "often among people who use drugs and people experiencing homelessness. "
            "Foodborne outbreaks occur periodically. "
            "Vaccination rates remain below optimal levels in many high-risk groups."
        ),
        "ca_situation": (
            "California has experienced multiple hepatitis A outbreaks in recent years, "
            "particularly among people experiencing homelessness and people who use drugs. "
            "CDPH monitors hepatitis A cases and conducts outbreak investigations. "
            "Vaccination is available through county health departments for at-risk individuals."
        ),

        "cdc_link": "https://www.cdc.gov/hepatitis/hav/index.htm",
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/hepatitis-a.aspx",
        "ca_reporting_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Reportable-Disease-and-Conditions.aspx",
    },

    {
        "id": "hepatitis_b",
        "name": "Hepatitis B",
        "scientific_name": "Hepatitis B virus (HBV)",
        "category": "Vaccine-Preventable",
        "emoji": "🟠",
        "color": "#c2410c",
        "severity": "Moderate–Severe (chronic)",
        "vaccine_available": True,
        "reportable_ca": True,
        "last_updated": "March 2026",

        "at_a_glance": {
            "Transmission": "Blood, sexual contact, mother to child",
            "Incubation": "60–150 days (average 90 days)",
            "Contagious Period": "From weeks before symptoms through chronic infection",
            "Vaccine": "HepB vaccine — 95% effective, 3 doses",
        },

        "hero_stat": "580,000–2.4 million Americans living with chronic hepatitis B",
        "hero_context": "Leading cause of liver cancer worldwide · Most have no symptoms for decades",

        "overview": (
            "Hepatitis B is a serious liver infection caused by the hepatitis B virus (HBV). "
            "For some people, hepatitis B infection becomes chronic — lasting more than six months. "
            "Chronic hepatitis B can lead to serious complications including liver cirrhosis, liver failure, "
            "and liver cancer. The hepatitis B vaccine is safe, highly effective, and is recommended for all "
            "newborns and unvaccinated adults. Most adults with acute hepatitis B recover fully. "
            "However, infants and young children are more likely to develop chronic infection."
        ),

        "case_data": {
            "type": "bar",
            "title": "US Acute Hepatitis B Cases by Year (CDC)",
            "x": ["2015","2016","2017","2018","2019","2020","2021","2022","2023"],
            "y": [3370, 3218, 3407, 3322, 3192, 2167, 2390, 2525, 2900],
            "color": "#c2410c",
            "note": "Source: CDC. Acute cases represent the tip of the iceberg — most chronic cases are undiagnosed."
        },

        "symptoms_common": [
            "Abdominal pain",
            "Dark urine",
            "Fever",
            "Joint pain",
            "Loss of appetite",
            "Nausea and vomiting",
            "Weakness and fatigue",
            "Jaundice — yellowing of skin and eyes",
            "Note: Many people have NO symptoms for years",
        ],
        "symptoms_severe": [
            "Fulminant hepatic failure (acute liver failure) — rare",
            "Cirrhosis (liver scarring)",
            "Liver cancer (hepatocellular carcinoma)",
            "Liver failure requiring transplant",
        ],
        "when_to_seek_care": "See a provider if you develop jaundice, severe fatigue, or abdominal pain, or if you have had potential exposure to hepatitis B.",

        "transmission_routes": [
            "Sexual contact with an infected person",
            "Sharing needles, syringes, or drug preparation equipment",
            "Birth — from mother to baby (perinatal transmission)",
            "Contact with blood or open sores of an infected person",
            "Sharing personal items (razors, toothbrushes) with an infected person",
        ],
        "transmission_detail": (
            "Hepatitis B is 50–100 times more infectious than HIV. "
            "The virus can survive outside the body for at least 7 days. "
            "Mother-to-child transmission during birth is a major route globally. "
            "Unlike HIV, hepatitis B cannot be spread through casual contact."
        ),

        "high_risk_groups": [
            "Infants born to hepatitis B positive mothers",
            "People who inject drugs",
            "Men who have sex with men",
            "People with multiple sexual partners",
            "People with HIV",
            "Household contacts of people with chronic hepatitis B",
            "Healthcare workers with blood exposure",
            "People born in regions with high hepatitis B prevalence",
        ],

        "prevention": [
            "Hepatitis B vaccine — 3 doses (or 2-dose Heplisav-B series for adults)",
            "All newborns should receive the first dose at birth before leaving the hospital",
            "Post-exposure prophylaxis: vaccine + hepatitis B immune globulin (HBIG) within 24 hours",
            "Use condoms during sexual activity",
            "Never share needles, syringes, or personal items",
            "Healthcare workers: follow standard precautions",
            "Test all pregnant people for hepatitis B",
        ],

        "treatment": [
            "Acute hepatitis B: supportive care — most adults recover without treatment",
            "Chronic hepatitis B: antiviral medications (tenofovir, entecavir)",
            "Goal of treatment: suppress HBV, prevent cirrhosis and liver cancer",
            "Regular monitoring: liver function tests, ultrasound every 6 months",
            "Liver transplant for end-stage liver disease",
            "Interferon therapy for some patients",
        ],
        "treatment_note": "Chronic hepatitis B requires long-term management. Antiviral therapy can suppress the virus but rarely cures it. Regular monitoring is essential.",

        "immunization": {
            "why_important": (
                "The hepatitis B vaccine is one of the great success stories of modern medicine — "
                "it is the world's first cancer-preventing vaccine. "
                "Hepatitis B is the leading cause of liver cancer worldwide. "
                "The vaccine is 95% effective and provides long-lasting (likely lifelong) protection. "
                "An estimated 580,000 to 2.4 million Americans live with chronic hepatitis B, "
                "many undiagnosed. Universal infant vaccination has dramatically reduced new infections."
            ),
            "schedules": [
                {
                    "group": "Newborns — Birth dose",
                    "color": "#c2410c",
                    "doses": "Dose 1 at birth (within 24 hours)",
                    "schedule": "Dose 1: within 24 hours of birth · Dose 2: 1–2 months · Dose 3: 6–18 months",
                    "effectiveness": "95% after 3-dose series",
                    "notes": "Required before leaving the hospital. Critical for infants born to HBsAg-positive mothers — also give HBIG within 12 hours of birth.",
                },
                {
                    "group": "Infants born to HBsAg-positive mothers",
                    "color": "#991b1b",
                    "doses": "HepB vaccine + HBIG",
                    "schedule": "Both within 12 hours of birth · Complete 3-dose series · Test at 9–12 months",
                    "effectiveness": "95% effective at preventing perinatal transmission",
                    "notes": "HBIG (0.5mL IM) + HepB vaccine must be given within 12 hours of birth. Test infant for HBsAg and anti-HBs at 9–12 months to confirm protection.",
                },
                {
                    "group": "Children & Adolescents — Catch-up",
                    "color": "#b45309",
                    "doses": "3 doses",
                    "schedule": "0, 1–2 months, 4–6 months from first dose",
                    "effectiveness": "95% after 3-dose series",
                    "notes": "All unvaccinated children and adolescents should be vaccinated. Required for California school entry.",
                },
                {
                    "group": "Adults — Standard or accelerated",
                    "color": "#c2410c",
                    "doses": "3 doses (standard) OR 2 doses Heplisav-B",
                    "schedule": "Standard: 0, 1, 6 months · Heplisav-B: 0, 1 month (adults 18+ only)",
                    "effectiveness": "95% after standard series · 90-94% after Heplisav-B",
                    "notes": "Heplisav-B (2 doses) preferred for adults 18+ for faster completion. Not approved for pregnancy. All adults not previously vaccinated should get vaccinated.",
                },
                {
                    "group": "Post-Exposure Prophylaxis (PEP)",
                    "color": "#7f1d1d",
                    "doses": "HepB vaccine ± HBIG",
                    "schedule": "Within 24 hours of exposure (ideally as soon as possible)",
                    "effectiveness": "Highly effective when given promptly",
                    "notes": "Unvaccinated: HBIG + HepB vaccine within 24 hours. Vaccinated: check anti-HBs titer — if adequate, no action needed. Consult health department for occupational exposures.",
                },
            ],
            "post_exposure": (
                "For unvaccinated or incompletely vaccinated people exposed to HBV: "
                "Give HBIG (0.06mL/kg IM) AND HepB vaccine at separate sites within 24 hours (ideally within 12 hours). "
                "For sexual exposures: treat within 24 hours if HBsAg-positive source. "
                "For perinatal exposure (mother HBsAg-positive): HBIG + vaccine within 12 hours of birth."
            ),
            "where_to_get": (
                "Available at your doctor's office, pharmacies, and county health departments. "
                "All pregnant people in California are tested for HBsAg at first prenatal visit. "
                "Covered by most insurance including Medi-Cal. VFC for uninsured children. "
                "Schedule at MyTurn.ca.gov."
            ),
        },

        "current_situation": (
            "An estimated 580,000 to 2.4 million Americans are living with chronic hepatitis B, "
            "many undiagnosed. Hepatitis B is the leading cause of liver cancer worldwide. "
            "Improved vaccination coverage has significantly reduced new infections in the US."
        ),
        "ca_situation": (
            "California requires hepatitis B vaccination for school entry. "
            "CDPH provides hepatitis B testing and vaccination through local health departments. "
            "High prevalence in Asian and Pacific Islander communities in California. "
            "All pregnant Californians are tested for hepatitis B as part of prenatal care."
        ),

        "cdc_link": "https://www.cdc.gov/hepatitis/hbv/index.htm",
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/hepatitis-b.aspx",
        "ca_reporting_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Reportable-Disease-and-Conditions.aspx",
    },

    # ══════════════════════════════════════
    # ENVIRONMENTAL / FUNGAL
    # ══════════════════════════════════════

    {
        "id": "valley_fever",
        "name": "Valley Fever",
        "scientific_name": "Coccidioides immitis / posadasii",
        "category": "Environmental / Fungal",
        "emoji": "🌵",
        "color": "#b45309",
        "severity": "Mild–Severe",
        "vaccine_available": False,
        "reportable_ca": True,
        "last_updated": "March 2026",

        "at_a_glance": {
            "Transmission": "Inhaling fungal spores from soil — NOT person to person",
            "Incubation": "1–3 weeks",
            "Contagious Period": "NOT contagious person to person",
            "Vaccine": "No vaccine available",
        },

        "hero_stat": "1,000+ Californians hospitalized from Valley Fever annually",
        "hero_context": "Record cases in 2024 · Central Valley and Central Coast at highest risk",

        "overview": (
            "Valley fever (coccidioidomycosis) is a disease caused by a fungus (Coccidioides) "
            "that lives in the soil in California's Central Valley, Central Coast, and parts of the "
            "southwestern United States. People get valley fever by inhaling the fungal spores — "
            "it cannot spread from person to person. Most people have no symptoms or mild illness, "
            "but some develop serious pneumonia-like illness. There is currently no vaccine."
        ),

        "case_data": {
            "type": "bar",
            "title": "California Valley Fever Cases by Year (CDPH)",
            "x": ["2018","2019","2020","2021","2022","2023","2024"],
            "y": [5378, 6034, 6563, 8117, 9087, 9500, 11200],
            "color": "#b45309",
            "note": "Source: CDPH. 2024 estimated — record high. Cases rising due to climate patterns."
        },

        "symptoms_common": [
            "Fatigue (most common and often most prolonged symptom)",
            "Cough",
            "Difficulty breathing",
            "Fever",
            "Night sweats",
            "Muscle or joint pain",
            "Chest pain",
            "Skin rash (erythema nodosum — red, painful bumps on legs)",
        ],
        "symptoms_severe": [
            "Severe or worsening pneumonia",
            "Disseminated disease — spreads to skin, bones, joints, brain",
            "Coccidioidal meningitis — life-threatening brain/spinal cord infection",
            "Bone and joint destruction",
            "Skin lesions and abscesses",
        ],
        "when_to_seek_care": "See a provider if you have been in a dusty area and develop flu-like symptoms lasting more than 7–10 days. Valley fever can look exactly like COVID-19 or flu — a blood test is needed to diagnose it.",

        "transmission_routes": [
            "Inhaling Coccidioides spores from disturbed soil",
            "Activities that raise dust: construction, farming, archaeology, gardening",
            "Windstorms in endemic areas",
            "NOT spread person to person",
            "NOT spread from animals to people",
        ],
        "transmission_detail": (
            "Valley fever is caused by a soil fungus, not a person-to-person pathogen. "
            "The fungus grows in the dry, alkaline soils of California's Central Valley and Central Coast. "
            "When the soil is disturbed, tiny fungal spores become airborne and are inhaled."
        ),

        "high_risk_groups": [
            "People 60 years or older",
            "Black and Filipino individuals (higher risk of disseminated disease)",
            "Pregnant people (especially in third trimester)",
            "People with diabetes",
            "Immunocompromised individuals (HIV, transplant, chemotherapy)",
            "Construction and agricultural workers in endemic areas",
            "Military personnel training in endemic areas",
        ],

        "prevention": [
            "No vaccine available",
            "Stay indoors with windows closed during dust storms",
            "Keep car windows closed when driving through dusty areas",
            "Wear a properly fitted N95 respirator when working in dusty conditions",
            "Wet soil before digging or disturbing it",
            "High-risk individuals may consider antifungal prophylaxis (discuss with provider)",
        ],

        "treatment": [
            "Mild cases: antifungal medication (fluconazole or itraconazole) for 3–6 months",
            "Severe cases: amphotericin B initially, then oral antifungals long-term",
            "Meningitis: lifelong fluconazole treatment",
            "Surgical drainage for abscesses in some cases",
        ],
        "treatment_note": "Not all valley fever cases require antifungal treatment — mild cases in healthy people often resolve on their own. Your provider will determine the best approach.",

        "current_situation": (
            "Valley fever cases surged to record levels in California in 2024. "
            "California accounts for approximately 65% of all US valley fever cases. "
            "Cases are increasing — likely due to climate patterns (drought followed by wet winters)."
        ),
        "ca_situation": (
            "California's Central Valley and Central Coast are the epicenter of valley fever in the US. "
            "Top affected counties: Kern, Kings, Fresno, Tulare, San Luis Obispo, Santa Barbara, Monterey. "
            "CDPH requires all valley fever cases to be reported to the local health department. "
            "2025 alert: CDPH urging clinicians to test for valley fever in patients with respiratory symptoms in endemic areas."
        ),

        "cdc_link": "https://www.cdc.gov/fungal/diseases/coccidioidomycosis/index.html",
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Coccidioidomycosis.aspx",
        "ca_reporting_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Reportable-Disease-and-Conditions.aspx",
    },

    # ══════════════════════════════════════
    # ENTERIC / FOODBORNE
    # ══════════════════════════════════════

    {
        "id": "norovirus",
        "name": "Norovirus",
        "scientific_name": "Norovirus (multiple genotypes)",
        "category": "Enteric / Foodborne",
        "emoji": "🤢",
        "color": "#059669",
        "severity": "Mild–Moderate",
        "vaccine_available": False,
        "reportable_ca": True,
        "last_updated": "March 2026",

        "at_a_glance": {
            "Transmission": "Fecal-oral, contaminated food/water, surfaces",
            "Incubation": "12–48 hours",
            "Contagious Period": "From onset until 2 days after recovery",
            "Vaccine": "No vaccine available",
        },

        "hero_stat": "19–21 million US cases annually",
        "hero_context": "Most common cause of foodborne illness in the US · 900 deaths annually",

        "overview": (
            "Norovirus is the most common cause of vomiting and diarrhea and foodborne illness in the US. "
            "The virus is highly contagious and can spread quickly in closed settings like daycare centers, "
            "schools, nursing homes, cruise ships, and restaurants. "
            "Most people recover within 1–3 days, but the illness can be serious for young children, "
            "older adults, and immunocompromised people."
        ),

        "case_data": None,

        "symptoms_common": [
            "Sudden onset vomiting (often projectile)",
            "Diarrhea",
            "Nausea",
            "Stomach pain or cramps",
            "Low-grade fever",
            "Headache",
            "Body aches",
        ],
        "symptoms_severe": [
            "Severe dehydration — especially in infants, elderly, immunocompromised",
            "Signs of dehydration: dry mouth, decreased urination, dizziness",
            "Bloody diarrhea (unusual — seek care if present)",
        ],
        "when_to_seek_care": "Seek care if you cannot keep liquids down for 24+ hours, have signs of severe dehydration, or blood in stool.",

        "transmission_routes": [
            "Fecal-oral route — tiny amounts of feces or vomit",
            "Contaminated food — especially raw shellfish, leafy greens, fresh produce",
            "Contaminated water",
            "Touching contaminated surfaces then touching mouth",
        ],
        "transmission_detail": (
            "Norovirus is extremely contagious — fewer than 20 viral particles can cause infection. "
            "The virus can survive on surfaces for weeks. "
            "Vomiting can spread the virus through the air in tiny particles."
        ),

        "high_risk_groups": [
            "Children in daycare and school settings",
            "Older adults in care facilities",
            "Immunocompromised individuals",
            "People in crowded settings (cruise ships, camps, hospitals)",
            "Food service workers",
        ],

        "prevention": [
            "Wash hands thoroughly with soap and water — hand sanitizer is LESS effective against norovirus",
            "Wash fruits and vegetables thoroughly",
            "Cook oysters and shellfish thoroughly",
            "Clean and disinfect contaminated surfaces with bleach solution",
            "Stay home when sick and for 2 days after symptoms resolve",
            "Do not prepare food for others while sick",
        ],

        "treatment": [
            "No antiviral treatment available",
            "Oral rehydration — drink plenty of fluids to prevent dehydration",
            "Oral rehydration solutions (Pedialyte) for children and high-risk individuals",
            "IV fluids for severe dehydration",
            "Rest",
        ],
        "treatment_note": "The most important treatment is staying hydrated. Avoid caffeine and alcohol. Oral rehydration solutions are best for infants and elderly.",

        "current_situation": (
            "Norovirus causes 19–21 million illnesses, 109,000 hospitalizations, and ~900 deaths in the US annually. "
            "Outbreaks occur year-round but peak November through April."
        ),
        "ca_situation": (
            "CDPH monitors norovirus outbreaks through the California Reportable Disease Surveillance system. "
            "Outbreaks in schools, daycare centers, healthcare facilities, and restaurants are investigated by local health departments. "
            "Food handlers should be excluded from work while symptomatic and for 48 hours after recovery."
        ),

        "cdc_link": "https://www.cdc.gov/norovirus/index.html",
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/InfectiousDiseases/NorovirusAndViralGastroenteritis.aspx",
        "ca_reporting_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Reportable-Disease-and-Conditions.aspx",
    },

    # ══════════════════════════════════════
    # VECTOR-BORNE
    # ══════════════════════════════════════

    {
        "id": "west_nile",
        "name": "West Nile Virus",
        "scientific_name": "West Nile virus (WNV)",
        "category": "Vector-Borne",
        "emoji": "🦟",
        "color": "#16a34a",
        "severity": "Mild–Severe (neurological)",
        "vaccine_available": False,
        "reportable_ca": True,
        "last_updated": "March 2026",

        "at_a_glance": {
            "Transmission": "Mosquito bite (Culex species)",
            "Incubation": "2–14 days",
            "Contagious Period": "NOT person to person (mosquito-borne only)",
            "Vaccine": "No human vaccine available",
        },

        "hero_stat": "~2,500 human WNV cases reported in the US per year",
        "hero_context": "California is one of the highest burden states · 80% of infections have no symptoms",

        "overview": (
            "West Nile virus (WNV) is a mosquito-borne disease spread primarily through "
            "the bite of an infected Culex mosquito. About 80% of people infected have no symptoms. "
            "About 20% develop a fever and other symptoms. "
            "About 1 in 150 people develop severe neurological illness. "
            "Older adults and immunocompromised people are at highest risk for severe disease."
        ),

        "case_data": {
            "type": "bar",
            "title": "California West Nile Virus Human Cases by Year (CDPH)",
            "x": ["2018","2019","2020","2021","2022","2023","2024"],
            "y": [327, 167, 207, 350, 487, 318, 420],
            "color": "#16a34a",
            "note": "Source: CDPH WNV Surveillance. Peak transmission season: July–October."
        },

        "symptoms_common": [
            "Fever",
            "Headache",
            "Body aches",
            "Joint pain",
            "Vomiting and diarrhea",
            "Rash on the trunk of the body",
            "Fatigue that can last weeks to months",
        ],
        "symptoms_severe": [
            "West Nile encephalitis — inflammation of the brain",
            "West Nile meningitis — inflammation of membranes around brain/spinal cord",
            "West Nile poliomyelitis — paralysis",
            "Severe headache, high fever, neck stiffness",
            "Stupor, disorientation, coma",
            "Tremors and convulsions",
            "Paralysis or muscle weakness",
        ],
        "when_to_seek_care": "Seek immediate care if you develop severe headache, high fever, neck stiffness, confusion, or weakness — these are signs of neurological WNV.",

        "transmission_routes": [
            "Bite of an infected Culex mosquito — primary route",
            "Blood transfusion (rare — blood supply is screened)",
            "Organ transplant (rare)",
            "Mother to baby during pregnancy or breastfeeding (rare)",
            "NOT spread person to person through casual contact",
        ],
        "transmission_detail": (
            "West Nile virus cycles between mosquitoes and birds. "
            "Humans are 'dead-end' hosts — infected people cannot infect mosquitoes. "
            "The Culex mosquito bites mainly at dawn and dusk. "
            "Peak transmission season in California is July through October."
        ),

        "high_risk_groups": [
            "Adults 50 years and older — highest risk for severe disease",
            "Immunocompromised individuals",
            "People who work or spend time outdoors during mosquito season",
            "People in areas with high mosquito populations",
        ],

        "prevention": [
            "Use EPA-registered insect repellent (DEET, picaridin, IR3535, oil of lemon eucalyptus)",
            "Wear long sleeves and pants during dawn and dusk",
            "Install or repair window and door screens",
            "Eliminate standing water where mosquitoes breed",
            "Report dead birds to local health department (signals WNV activity)",
        ],

        "treatment": [
            "No specific antiviral treatment available",
            "Mild cases: rest, fluids, OTC pain relievers for fever",
            "Severe neurological cases: hospitalization, supportive care",
            "IV fluids, respiratory support, prevention of secondary infections",
        ],
        "treatment_note": "There is no specific treatment or vaccine for West Nile virus. Prevention through mosquito control and personal protection is essential.",

        "current_situation": (
            "West Nile virus circulates annually in the US from summer through fall. "
            "Approximately 2,500 human cases are reported each year. "
            "California, Texas, Arizona, and Colorado consistently report the most cases. "
            "2024 was an above-average year for WNV in California."
        ),
        "ca_situation": (
            "California is one of the highest-burden states for West Nile virus in the US. "
            "WNV is found in mosquitoes and birds throughout California from July to October. "
            "CDPH monitors WNV activity through dead bird testing, mosquito trapping, and human case reports. "
            "Report dead birds at cdph.ca.gov/westnile."
        ),

        "cdc_link": "https://www.cdc.gov/west-nile-virus/index.html",
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/WNV/CaliforniasMosquitoControlProgram.aspx",
        "ca_reporting_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Reportable-Disease-and-Conditions.aspx",
    },

    # ══════════════════════════════════════
    # EMERGING INFECTIOUS DISEASE
    # ══════════════════════════════════════

    {
        "id": "mpox",
        "name": "Mpox",
        "scientific_name": "Monkeypox virus (clade I and II)",
        "category": "Emerging Infectious Disease",
        "emoji": "⚠️",
        "color": "#9333ea",
        "severity": "Mild–Severe",
        "vaccine_available": True,
        "reportable_ca": True,
        "last_updated": "March 2026",

        "at_a_glance": {
            "Transmission": "Direct skin contact, sexual contact, respiratory (prolonged)",
            "Incubation": "3–17 days (usually 7–14 days)",
            "Contagious Period": "Symptom onset until all rash lesions have crusted and fallen off",
            "Vaccine": "JYNNEOS — 2 doses, 28 days apart",
        },

        "hero_stat": "95,000+ confirmed mpox cases in the US since 2022",
        "hero_context": "Clade I mpox declared global health emergency by WHO August 2024 · JYNNEOS highly effective",

        "overview": (
            "Mpox (formerly monkeypox) is a viral disease caused by the monkeypox virus, "
            "a member of the same family as smallpox. "
            "In 2022, a global outbreak occurred — primarily affecting men who have sex with men — "
            "spreading to over 100 countries including the US. "
            "In August 2024, WHO declared a global health emergency due to a more severe Clade I strain "
            "surging in Central Africa. The JYNNEOS vaccine is highly effective and recommended for those at risk."
        ),

        "case_data": {
            "type": "bar",
            "title": "US Mpox Cases by Year (CDC)",
            "x": ["2022", "2023", "2024", "2025*"],
            "y": [31755, 1727, 2063, 900],
            "color": "#9333ea",
            "note": "Source: CDC Mpox Surveillance. 2022 peak during global outbreak. 2025 through Q1. Low-level ongoing transmission."
        },

        "symptoms_common": [
            "Rash progressing through stages: macules → papules → vesicles → pustules → scabs",
            "Rash often begins near site of infection, then may spread to face, trunk, extremities",
            "Rash may appear on palms, soles, genitals, and mouth",
            "Swollen lymph nodes (key feature distinguishing mpox from smallpox/chickenpox)",
            "Fever",
            "Chills, exhaustion",
            "Muscle aches and backache",
            "Headache",
        ],
        "symptoms_severe": [
            "Severe rash covering large body surface area",
            "Secondary bacterial skin infections",
            "Pneumonia",
            "Encephalitis (brain inflammation)",
            "Eye involvement leading to vision loss",
            "Proctitis — severe rectal pain and inflammation",
            "Death (rare — higher risk in immunocompromised, Clade I strain)",
        ],
        "when_to_seek_care": "See a provider if you develop an unexplained rash — especially with flu-like symptoms or lymph node swelling. Call ahead before going to a clinic.",

        "transmission_routes": [
            "Direct contact with mpox rash, scabs, or body fluids",
            "Intimate physical contact including sexual contact",
            "Touching contaminated clothing, bedding, or towels",
            "Respiratory droplets during prolonged face-to-face contact",
            "From infected animals (rodents in endemic regions)",
        ],
        "transmission_detail": (
            "Mpox spreads through close, often skin-to-skin contact. "
            "The 2022 global outbreak spread primarily through sexual networks among men who have sex with men. "
            "The Clade I strain in Africa (2024) appears to spread more easily — including among children — "
            "raising concern about broader transmission pathways."
        ),

        "high_risk_groups": [
            "Men who have sex with men (MSM) — especially those with multiple partners",
            "People with HIV — higher risk of severe disease",
            "People who have had recent skin-to-skin contact with an infected person",
            "Healthcare workers caring for mpox patients",
            "People traveling to endemic areas (Central Africa)",
            "Sex workers",
        ],

        "prevention": [
            "JYNNEOS vaccine — 2 doses, 28 days apart (highly effective)",
            "Post-exposure vaccination within 4 days of exposure",
            "Avoid close contact with people who have mpox",
            "Avoid contact with rashes or sores",
            "Wash hands frequently with soap and water",
            "Use condoms and discuss sexual health with partners",
            "Isolate until all lesions have crusted and fallen off",
        ],

        "treatment": [
            "Tecovirimat (TPOXX) — antiviral, most effective for severe cases or high-risk patients",
            "Cidofovir and brincidofovir — alternative antivirals",
            "Supportive care: pain management, wound care, treat secondary infections",
            "Vaccinia immune globulin (VIG) for severe cases",
        ],
        "treatment_note": "Tecovirimat (TPOXX) is available through CDPH and local health departments for eligible patients. Contact your provider or local health department if you have mpox symptoms.",

        "immunization": {
            "why_important": (
                "Vaccination is an important tool in stopping the spread of mpox. "
                "If you have certain risk factors that make you eligible, you can help protect yourself "
                "from mpox by getting the 2-dose JYNNEOS vaccine. "
                "The second dose should be given 4 weeks (28 days) after the first dose. "
                "If you cannot get your second dose on time, get it as soon as possible to complete the series. "
                "Getting both doses gives you the best protection against mpox. "
                "During the 2022 outbreak, vaccination significantly reduced cases among vaccinated individuals. "
                "The WHO declared Clade I mpox a global health emergency in August 2024."
            ),
            "schedules": [
                {
                    "group": "💉 JYNNEOS — Standard Pre-Exposure (subcutaneous)",
                    "color": "#9333ea",
                    "doses": "2 doses",
                    "schedule": "Dose 1 any time · Dose 2: 28 days (4 weeks) after Dose 1",
                    "effectiveness": "~85% against clinical mpox after 2 doses",
                    "notes": "The 2nd dose should be given 28 days after the first. If you cannot get Dose 2 on time, get it as soon as possible. Both doses of the same brand must be used. Full protection requires 2 weeks after Dose 2.",
                },
                {
                    "group": "💉 JYNNEOS — Intradermal (dose-sparing, ages 18+)",
                    "color": "#7c3aed",
                    "doses": "2 doses (0.1mL each — 1/5 the standard dose)",
                    "schedule": "Dose 1 any time · Dose 2: 28 days after Dose 1",
                    "effectiveness": "Similar immune response to subcutaneous based on immunogenicity data",
                    "notes": "Adults 18+ only. Used to expand vaccine supply during outbreaks. May cause more visible skin reactions at injection site. If you cannot get Dose 2 on time, get it as soon as possible.",
                },
                {
                    "group": "🚨 Post-Exposure Prophylaxis (PEP)",
                    "color": "#6d28d9",
                    "doses": "2 doses (or 1 dose if supply is limited)",
                    "schedule": "Best within 4 days of exposure · Can give up to 14 days after exposure",
                    "effectiveness": "Most effective within 4 days of exposure",
                    "notes": "Given to close contacts of confirmed mpox cases. If given 4–14 days after exposure, may reduce severity even if it does not fully prevent disease. Contact your local health department immediately.",
                },
                {
                    "group": "🛡️ Immunocompromised Individuals",
                    "color": "#9333ea",
                    "doses": "3 doses (subcutaneous only)",
                    "schedule": "Doses at Day 0, Day 28, and Day 42 (2 weeks after Dose 2)",
                    "effectiveness": "3-dose series recommended for adequate immune response",
                    "notes": "ACIP recommends 3 doses for people who are severely immunocompromised. Intradermal route is NOT recommended for immunocompromised individuals.",
                },
            ],
            "who_should_vaccinate": [
                "You had known or suspected exposure to someone with mpox",
                "You had a sex partner in the past 2 weeks who was diagnosed with mpox",
                "Gay, bisexual, or other men who have sex with men, or transgender/nonbinary people — with a recent new STI diagnosis, more than one sex partner, or sex at a commercial sex venue in the past 6 months",
                "You have a sex partner with any of the above risks",
                "You anticipate experiencing any of the above scenarios",
                "Traveling to a country with Clade I mpox and anticipate sex with new partners or at commercial sex venues",
                "At risk for occupational exposure to orthopoxviruses (certain lab workers, healthcare workers caring for mpox patients)",
            ],
            "do_not_vaccinate": [
                "You had a severe allergic reaction (anaphylaxis) after a previous JYNNEOS dose or to a vaccine component",
                "Talk to your provider if you had an allergic reaction to gentamicin, ciprofloxacin, or chicken/egg protein",
            ],
            "side_effects_note": (
                "Not everyone has side effects, but some people do. "
                "The most common side effects are pain, redness, and itching at the injection site. "
                "You might also experience fever, headache, tiredness, nausea, chills, and muscle aches. "
                "These are signs that your immune system is responding — not that you are getting sick."
            ),
            "post_exposure": (
                "PEP: Give JYNNEOS vaccine as soon as possible after exposure to a confirmed mpox case. "
                "Most effective within 4 days of last exposure. "
                "Can be given up to 14 days after exposure — may still reduce severity even if it does not prevent disease. "
                "Contact your local health department or CDPH for PEP access."
            ),
            "where_to_get": (
                "Free JYNNEOS vaccine is available for eligible Californians through local health departments. "
                "Find mpox vaccine locations at: www.cdph.ca.gov/mpox. "
                "CDPH Sexual Health Clinics provide vaccines without appointments in many counties. "
                "May also be available at STI clinics, some community health centers, and some providers."
            ),
        },

        "current_situation": (
            "Mpox cases in the US declined significantly after the 2022 peak but continue at low levels. "
            "In August 2024, WHO declared a global public health emergency due to Clade I mpox surge in Central Africa. "
            "Clade I has been identified in a small number of travelers to the US. "
            "JYNNEOS vaccine availability has expanded significantly since 2022."
        ),
        "ca_situation": (
            "California was one of the most affected states during the 2022 mpox outbreak. "
            "CDPH continues to monitor mpox cases and provide JYNNEOS vaccines through local health departments. "
            "CDPH activated a Clade I mpox response in 2024 following the WHO emergency declaration. "
            "Free JYNNEOS vaccines are available for eligible Californians through local health departments and sexual health clinics."
        ),

        "cdc_link": "https://www.cdc.gov/poxvirus/mpox/index.html",
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Mpox.aspx",
        "ca_reporting_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Reportable-Disease-and-Conditions.aspx",
    },

    {
        "id": "salmonella",
        "name": "Salmonellosis (Salmonella)",
        "scientific_name": "Salmonella enterica",
        "category": "Foodborne Illness",
        "emoji": "🥚",
        "color": "#ca8a04",
        "severity": "Moderate — usually self-limiting; severe in elderly, infants, immunocompromised",
        "vaccine_available": False,
        "reportable_ca": True,
        "last_updated": "March 2026",
        "at_a_glance": {
            "Transmission": "Contaminated food, water, animals",
            "Incubation": "6 hours – 6 days",
            "Contagious": "Yes (fecal-oral)",
            "Duration": "4–7 days",
            "Vaccine": "No vaccine available",
        },
        "hero_stat": "1.35 million Salmonella infections in the US each year",
        "hero_context": "Leading cause of foodborne illness in the US · 26,500 hospitalizations annually · CDC 2024",
        "overview": (
            "Salmonellosis is a bacterial infection caused by Salmonella bacteria. "
            "It is one of the most common foodborne illnesses in the United States. "
            "Most people recover without treatment, but severe cases require hospitalization. "
            "Poultry, eggs, beef, and produce are common sources."
        ),
        "symptoms_common": [
            "Diarrhea (may be bloody)", "Stomach cramps and pain",
            "Nausea and vomiting", "Fever (usually 100–102°F)",
            "Headache", "Chills",
        ],
        "symptoms_severe": [
            "High fever over 102°F for more than 3 days",
            "Bloody diarrhea lasting more than 3 days",
            "Signs of dehydration: extreme thirst, dry mouth, little urination",
            "Bacteremia (bacteria in bloodstream) — rare but life-threatening",
        ],
        "when_to_seek_care": "Seek care if fever >102°F, bloody diarrhea, symptoms lasting >1 week, or signs of dehydration.",
        "transmission_routes": [
            "Eating undercooked poultry, eggs, beef, or contaminated produce",
            "Contact with animals (reptiles, poultry, rodents) and their environments",
            "Cross-contamination during food preparation",
            "Drinking contaminated water",
            "Person-to-person (fecal-oral route) — especially in daycares",
        ],
        "transmission_detail": (
            "Salmonella is most commonly spread through contaminated food — "
            "especially raw or undercooked poultry, eggs, and beef. "
            "Fresh produce contaminated during growing or processing is increasingly common. "
            "Reptiles such as turtles, lizards, and snakes are common sources in household outbreaks."
        ),
        "high_risk_groups": [
            "Children under 5 years old", "Adults 65 and older",
            "Immunocompromised individuals", "Pregnant people",
            "People on antacid medications (reduces stomach acid that kills bacteria)",
            "People with inflammatory bowel disease",
        ],
        "prevention": [
            "Cook poultry to 165°F, ground beef to 160°F, eggs until yolk is firm",
            "Wash hands thoroughly after handling raw meat, eggs, or animals",
            "Refrigerate perishable foods within 2 hours",
            "Avoid cross-contamination — separate raw meat from other foods",
            "Wash fruits and vegetables before eating",
            "Supervise young children around reptiles and backyard poultry",
        ],
        "treatment": [
            "Most cases resolve without antibiotics in 4–7 days",
            "Oral rehydration — drink plenty of fluids",
            "Antibiotics (ciprofloxacin, azithromycin) for severe cases or high-risk patients",
            "Hospitalization for severe dehydration or bacteremia",
        ],
        "treatment_note": "Antibiotics are NOT recommended for uncomplicated Salmonella — they can prolong carrier state and promote resistance.",
        "current_situation": (
            "Salmonella remains the leading cause of foodborne illness outbreaks in the US. "
            "In 2024, the CDC investigated multiple multistate Salmonella outbreaks linked to cucumbers, "
            "backyard poultry, and deli meats. Antibiotic-resistant Salmonella strains are increasing."
        ),
        "ca_situation": (
            "California reports approximately 5,000–7,000 Salmonella cases annually. "
            "CDPH investigates all clusters and outbreaks. "
            "San Diego County consistently reports among the highest rates in the state."
        ),
        "case_data": {
            "type": "bar",
            "title": "US Salmonella Cases — Annual (CDC)",
            "x": ["2019","2020","2021","2022","2023","2024*"],
            "y": [8172, 6175, 7105, 7936, 8109, 7800],
            "color": "#ca8a04",
            "note": "Reported culture-confirmed cases. Actual cases estimated at 1.35M/year. Source: CDC NORS."
        },
        "cdc_link": "https://www.cdc.gov/salmonella/",
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/InfectiousDiseases/Salmonellosis.aspx",
        "ca_reporting_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Reportable-Disease-and-Conditions.aspx",
    },

    {
        "id": "dengue",
        "name": "Dengue Fever",
        "scientific_name": "Dengue virus (DENV 1–4)",
        "category": "Vector-Borne",
        "emoji": "🦟",
        "color": "#b45309",
        "severity": "Moderate to Severe — dengue hemorrhagic fever can be fatal",
        "vaccine_available": True,
        "reportable_ca": True,
        "last_updated": "March 2026",
        "at_a_glance": {
            "Transmission": "Aedes mosquito bite",
            "Incubation": "4–10 days",
            "Contagious": "Not person-to-person",
            "Duration": "2–7 days (fever)",
            "Vaccine": "Dengvaxia (9–16 yr, prior infection only)",
        },
        "hero_stat": "Record 6.6 million dengue cases reported globally in 2024",
        "hero_context": "WHO declared dengue a global health concern · 5x increase since 2000 · Travel-associated cases rising in California",
        "overview": (
            "Dengue fever is a mosquito-borne viral infection caused by any of four dengue virus serotypes. "
            "It is transmitted primarily by the Aedes aegypti mosquito. "
            "In 2024, dengue saw record global cases. "
            "While rare locally, California sees imported cases from travelers returning from endemic regions. "
            "Severe dengue (dengue hemorrhagic fever) can cause organ failure and death."
        ),
        "symptoms_common": [
            "Sudden high fever (104°F / 40°C)",
            "Severe headache", "Pain behind the eyes",
            "Muscle and joint pain ('breakbone fever')",
            "Nausea and vomiting",
            "Skin rash (appears 2–5 days after fever)",
            "Mild bleeding (nose or gums)",
        ],
        "symptoms_severe": [
            "Severe abdominal pain", "Persistent vomiting",
            "Rapid breathing", "Bleeding from gums or nose",
            "Blood in urine, stool, or vomit",
            "Fatigue, restlessness",
            "Severe dengue hemorrhagic fever — can be fatal without treatment",
        ],
        "when_to_seek_care": "Seek emergency care immediately for warning signs: severe abdominal pain, persistent vomiting, bleeding, or rapid deterioration after fever breaks.",
        "transmission_routes": [
            "Bite of infected Aedes aegypti or Aedes albopictus mosquito",
            "Day-biting mosquitoes — highest risk at dawn and dusk",
            "NOT transmitted person-to-person directly",
            "Rare: blood transfusion, organ transplant, during pregnancy",
        ],
        "transmission_detail": (
            "Dengue is spread exclusively through the bite of infected Aedes mosquitoes. "
            "Unlike malaria mosquitoes, Aedes mosquitoes bite primarily during the day. "
            "In California, Aedes aegypti has been detected in several Southern California counties, "
            "raising concern about potential local transmission during outbreaks."
        ),
        "high_risk_groups": [
            "Travelers to dengue-endemic regions (Latin America, Southeast Asia, Caribbean, Pacific Islands)",
            "Children in endemic areas", "People with prior dengue infection (risk of severe dengue)",
            "Pregnant women — can transmit to baby",
            "Immunocompromised individuals",
        ],
        "prevention": [
            "Use EPA-registered insect repellent (DEET, picaridin, IR3535)",
            "Wear long sleeves and pants in endemic areas",
            "Use air conditioning or window screens",
            "Eliminate standing water where mosquitoes breed",
            "Dengvaxia vaccine — only for ages 9–16 in highly endemic areas AND prior infection confirmed",
            "Consult travel medicine clinic 4–6 weeks before travel to endemic areas",
        ],
        "treatment": [
            "No specific antiviral treatment for dengue",
            "Rest and adequate hydration",
            "Acetaminophen (Tylenol) for fever and pain — NOT ibuprofen or aspirin (increase bleeding risk)",
            "Hospitalization for severe dengue — IV fluids, monitoring",
            "Blood transfusion for severe bleeding cases",
        ],
        "treatment_note": "AVOID aspirin, ibuprofen, and naproxen — these increase bleeding risk. Use acetaminophen only.",
        "current_situation": (
            "2024 was a record year for global dengue with 6.6 million cases reported. "
            "Puerto Rico declared a public health emergency. "
            "US mainland cases are almost all travel-associated. "
            "Florida reported rare local transmission cases. "
            "The WHO Global Vector Control Response emphasizes dengue as a growing threat."
        ),
        "ca_situation": (
            "California reports approximately 200–400 travel-associated dengue cases per year. "
            "Aedes aegypti mosquitoes have been detected in Los Angeles, Orange, San Bernardino, Fresno, and Madera counties. "
            "CDPH monitors for any potential local transmission. "
            "Travelers returning from endemic regions should seek evaluation for fever."
        ),
        "case_data": {
            "type": "line",
            "title": "Global Dengue Cases — Millions (WHO)",
            "x": ["2019","2020","2021","2022","2023","2024"],
            "y": [5.2, 4.1, 5.4, 4.2, 6.5, 6.6],
            "color": "#b45309",
            "note": "Source: WHO Dengue Situation Update 2024. Record cases globally."
        },
        "cdc_link": "https://www.cdc.gov/dengue/",
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/InfectiousDiseases/Dengue.aspx",
        "ca_reporting_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Reportable-Disease-and-Conditions.aspx",
    },

    {
        "id": "lyme",
        "name": "Lyme Disease",
        "scientific_name": "Borrelia burgdorferi",
        "category": "Vector-Borne",
        "emoji": "🕷️",
        "color": "#15803d",
        "severity": "Moderate to Severe — can cause chronic neurological and cardiac complications",
        "vaccine_available": False,
        "reportable_ca": True,
        "last_updated": "March 2026",
        "at_a_glance": {
            "Transmission": "Black-legged tick (deer tick) bite",
            "Incubation": "3–30 days",
            "Contagious": "Not person-to-person",
            "Duration": "Variable — can become chronic",
            "Vaccine": "No FDA-approved vaccine currently",
        },
        "hero_stat": "476,000 Americans diagnosed with Lyme disease each year",
        "hero_context": "Most common vector-borne disease in the US · Cases rising due to expanding tick range · CDC 2023",
        "overview": (
            "Lyme disease is the most common vector-borne disease in the United States. "
            "It is caused by the bacterium Borrelia burgdorferi and transmitted through the bite of infected black-legged ticks. "
            "If caught early, it is highly treatable with antibiotics. "
            "Untreated, it can spread to the heart, nervous system, and joints."
        ),
        "symptoms_common": [
            "Erythema migrans (bull's-eye rash) at tick bite site — appears in 70–80% of cases",
            "Fatigue", "Fever and chills",
            "Headache", "Muscle and joint aches",
            "Swollen lymph nodes",
        ],
        "symptoms_severe": [
            "Severe headaches and neck stiffness (meningitis)",
            "Facial palsy (Bell's palsy)",
            "Heart palpitations or irregular heartbeat (Lyme carditis)",
            "Arthritis — severe joint pain and swelling (especially knees)",
            "Nerve pain, tingling, or numbness",
            "Short-term memory problems",
        ],
        "when_to_seek_care": "Seek care immediately if you find an attached tick and develop a rash, fever, or flu-like symptoms within 30 days. Don't wait for a bull's-eye rash — it doesn't appear in all cases.",
        "transmission_routes": [
            "Bite of infected Ixodes scapularis (black-legged/deer tick) or Ixodes pacificus (western black-legged tick)",
            "Tick must be attached for 36–48 hours to transmit the bacteria",
            "NOT transmitted person-to-person",
            "NOT transmitted by mosquitoes, flies, or fleas",
        ],
        "transmission_detail": (
            "Lyme disease is transmitted only through the bite of infected black-legged ticks. "
            "In California, the western black-legged tick (Ixodes pacificus) is the primary vector. "
            "Ticks are most active in spring and summer but can be active year-round in mild climates. "
            "Wooded and grassy areas in Northern California — especially the Bay Area, North Coast, and foothills — have higher tick populations."
        ),
        "high_risk_groups": [
            "People who spend time outdoors in wooded or grassy areas",
            "Hikers, campers, hunters, and outdoor workers",
            "People in tick-endemic regions (Northeast US, Upper Midwest, Northern CA)",
            "Children ages 5–15 (play outdoors frequently)",
            "Adults ages 45–64 (outdoor recreational activities)",
        ],
        "prevention": [
            "Use EPA-approved tick repellents (DEET 20%+, picaridin, permethrin on clothing)",
            "Wear long sleeves, long pants, and tuck pants into socks in tick habitats",
            "Walk in the center of trails — avoid tall grass and brush",
            "Check for ticks daily — especially in hair, behind ears, armpits, groin",
            "Remove attached ticks promptly with fine-tipped tweezers",
            "Shower within 2 hours of outdoor activity",
            "Treat pets and check them for ticks",
        ],
        "treatment": [
            "Early Lyme disease: doxycycline, amoxicillin, or cefuroxime for 10–14 days",
            "Disseminated Lyme (heart or nervous system): IV ceftriaxone 14–28 days",
            "Lyme arthritis: oral antibiotics for 28 days",
            "Single prophylactic dose of doxycycline within 72 hours of tick bite (if tick attached >36 hrs)",
        ],
        "treatment_note": "Post-treatment Lyme disease syndrome (PTLDS) — some patients have lingering symptoms after treatment. No evidence that prolonged antibiotics help.",
        "current_situation": (
            "Lyme disease cases have tripled over the past 20 years in the US as tick populations expand. "
            "Climate change is extending tick season and geographic range. "
            "The CDC estimates only 1 in 7 cases is formally reported. "
            "A new vaccine (VLA15, Pfizer) is in Phase 3 trials as of 2024."
        ),
        "ca_situation": (
            "California reports approximately 100–200 confirmed Lyme disease cases per year, "
            "but actual numbers are likely higher due to underdiagnosis. "
            "Northern California — especially Humboldt, Mendocino, and Sonoma counties — has the highest risk. "
            "The western black-legged tick is found throughout coastal and forested areas."
        ),
        "case_data": {
            "type": "bar",
            "title": "US Confirmed Lyme Disease Cases (CDC)",
            "x": ["2019","2020","2021","2022","2023"],
            "y": [34945, 34945, 34945, 39760, 63000],
            "color": "#15803d",
            "note": "CDC estimates ~476,000 Americans diagnosed annually. Confirmed surveillance cases undercount actual burden."
        },
        "cdc_link": "https://www.cdc.gov/lyme/",
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/InfectiousDiseases/LymeDisease.aspx",
        "ca_reporting_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Reportable-Disease-and-Conditions.aspx",
    },

    {
        "id": "hiv",
        "name": "HIV/AIDS",
        "scientific_name": "Human Immunodeficiency Virus (HIV)",
        "category": "STI / Blood-Borne",
        "emoji": "🎗️",
        "color": "#dc2626",
        "severity": "Chronic — manageable with ART; fatal if untreated",
        "vaccine_available": False,
        "reportable_ca": True,
        "last_updated": "March 2026",
        "at_a_glance": {
            "Transmission": "Blood, sexual contact, breast milk",
            "Incubation": "2–4 weeks (acute); years to AIDS",
            "Contagious": "Yes — lifelong without cure",
            "Treatment": "ART — undetectable = untransmittable",
            "Vaccine": "No vaccine available",
        },
        "hero_stat": "39.9 million people living with HIV globally in 2023",
        "hero_context": "1.2 million people in the US living with HIV · ~13% undiagnosed · CDC 2023",
        "overview": (
            "HIV (Human Immunodeficiency Virus) attacks the immune system, specifically CD4 cells (T cells). "
            "Without treatment, HIV can progress to AIDS (Acquired Immunodeficiency Syndrome). "
            "With antiretroviral therapy (ART), people with HIV can live long, healthy lives. "
            "Undetectable = Untransmittable (U=U): people on effective ART with undetectable viral load cannot transmit HIV sexually."
        ),
        "symptoms_common": [
            "Acute HIV (2–4 weeks after infection): fever, chills, rash, night sweats, fatigue",
            "Swollen lymph nodes", "Muscle aches and joint pain",
            "Sore throat and mouth ulcers", "Headache",
            "Many people have no symptoms for years",
        ],
        "symptoms_severe": [
            "AIDS-defining illnesses: Pneumocystis pneumonia (PCP), Kaposi sarcoma",
            "Rapid unexplained weight loss", "Recurring fever or profuse night sweats",
            "Extreme fatigue", "Prolonged swelling of lymph glands",
            "Long-lasting diarrhea", "Sores in the mouth, anus, or genitals",
            "Neurological problems — memory loss, confusion",
        ],
        "when_to_seek_care": "Get tested if you may have been exposed. Anyone who is sexually active should know their HIV status. Testing is the only way to know.",
        "transmission_routes": [
            "Unprotected sexual contact (anal sex highest risk, vaginal, oral lower risk)",
            "Sharing needles, syringes, or other drug injection equipment",
            "Blood transfusion or organ transplant (rare in US with screening)",
            "Mother to child during pregnancy, birth, or breastfeeding",
            "NOT transmitted through casual contact, saliva, sweat, or tears",
        ],
        "transmission_detail": (
            "HIV is transmitted through specific bodily fluids: blood, semen, pre-seminal fluid, "
            "rectal fluids, vaginal fluids, and breast milk. "
            "The most common transmission routes in the US are sexual contact and sharing injection drug equipment. "
            "HIV cannot be transmitted through casual contact such as hugging, shaking hands, sharing dishes, or coughing."
        ),
        "high_risk_groups": [
            "Gay and bisexual men who have sex with men",
            "People who inject drugs",
            "Sexual partners of people with HIV",
            "Transgender women",
            "People with multiple sexual partners",
            "People in areas with high HIV prevalence",
        ],
        "prevention": [
            "PrEP (Pre-Exposure Prophylaxis) — daily pill or injectable cabotegravir that prevents HIV",
            "Condom use — highly effective when used consistently",
            "Regular HIV testing — know your status",
            "Treatment as prevention — people on ART with undetectable viral load cannot transmit HIV (U=U)",
            "Don't share needles — use sterile injection equipment",
            "PEP (Post-Exposure Prophylaxis) — emergency medication within 72 hours of exposure",
        ],
        "treatment": [
            "Antiretroviral therapy (ART) — combination of HIV medicines taken daily",
            "Goal: viral suppression to undetectable levels",
            "Long-acting injectable ART (cabotegravir + rilpivirine) — monthly or every 2 months",
            "PrEP: Truvada, Descovy (daily pill) or Apretude (injectable, every 2 months)",
            "PEP: 28-day course of ART medications — must start within 72 hours of exposure",
        ],
        "treatment_note": "U=U — Undetectable = Untransmittable. People on ART with undetectable viral load cannot sexually transmit HIV. This is scientifically proven.",
        "current_situation": (
            "There are approximately 1.2 million people living with HIV in the US. "
            "About 13% — roughly 158,500 people — don't know they are infected. "
            "In 2022, about 32,100 new HIV diagnoses were made in the US. "
            "The CDC recommends HIV testing for everyone ages 13–64 at least once, "
            "and more frequently for those at higher risk."
        ),
        "ca_situation": (
            "California has approximately 134,000 people living with HIV, the most of any state. "
            "Los Angeles, San Francisco, and San Diego counties account for the majority of cases. "
            "California's Getting to Zero initiative aims to achieve 75% reduction in new HIV diagnoses. "
            "PrEP is available free at California county health departments and Planned Parenthood."
        ),
        "case_data": {
            "type": "bar",
            "title": "New HIV Diagnoses in the US (CDC)",
            "x": ["2018","2019","2020","2021","2022"],
            "y": [36891, 34800, 30635, 32100, 32100],
            "color": "#dc2626",
            "note": "Source: CDC. 2020 decline partly due to reduced testing during COVID-19 pandemic."
        },
        "cdc_link": "https://www.cdc.gov/hiv/",
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DOA/Pages/OAindex.aspx",
        "ca_reporting_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Reportable-Disease-and-Conditions.aspx",
    },
]

# ── Helper functions ──────────────────────
def get_disease(disease_id):
    for d in DISEASES:
        if d["id"] == disease_id:
            return d
    return None

def get_by_category(category):
    return [d for d in DISEASES if d["category"] == category]

CATEGORIES = list(dict.fromkeys(d["category"] for d in DISEASES))
from data.diseases_patch import _apply_patch; _apply_patch(DISEASES)
