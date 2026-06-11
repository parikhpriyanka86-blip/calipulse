"""
CaliPulse — Clinical Decision Support
Structured protocols for: Measles, TB, Hantavirus, Ebola
Sources: CDC, CDPH, WHO clinical guidance
"""

PROTOCOLS = {
    "Measles": {
        "color": "#C0152A",
        "icd10": "B05",
        "pathogen": "Measles virus (Paramyxovirus)",
        "transmission": "Airborne — highly contagious (R0: 12–18)",
        "incubation": "7–21 days (average 11–12 days)",
        "contagious_period": "4 days before to 4 days after rash onset",
        "ca_reportable": True,
        "report_within": "Immediately (same business day)",
        "notifiable": "Immediately to local health dept + CDPH",

        "risk_factors": [
            "Unvaccinated or incompletely vaccinated",
            "International travel or contact with travelers",
            "Born 1957–1989 (may have received only 1 MMR dose)",
            "Immunocompromised regardless of vaccination status",
            "Infants under 12 months (not yet eligible for MMR)",
            "Healthcare workers without confirmed immunity",
        ],

        "clinical_presentation": {
            "prodrome": [
                "High fever (>104°F / 40°C) — 3–5 days before rash",
                "Cough (characteristically harsh/barking)",
                "Coryza (profuse runny nose)",
                "Conjunctivitis (red, watery eyes)",
                "Koplik spots (pathognomonic): blue-white spots on buccal mucosa",
            ],
            "rash": [
                "Erythematous maculopapular rash — begins at hairline/face",
                "Spreads cephalocaudally — face → trunk → extremities",
                "Rash duration 5–6 days; fades in order of appearance",
                "Fever typically persists through rash",
            ],
            "complications": [
                "Pneumonia — most common cause of death (1–5 per 1,000 cases)",
                "Encephalitis — 1 per 1,000 cases (15% mortality)",
                "Otitis media — 1 per 10 cases",
                "Subacute sclerosing panencephalitis (SSPE) — rare, fatal",
                "Measles inclusion body encephalitis in immunocompromised",
                "Severe diarrhea and dehydration",
            ],
        },

        "diagnosis": [
            "Clinical diagnosis if classic presentation + epidemiological link",
            "Confirmatory: Measles IgM serology (positive 3+ days after rash)",
            "RT-PCR: nasopharyngeal/throat swab or urine (preferred within 3 days of rash)",
            "Contact CDPH for expedited testing during outbreak",
            "Do NOT wait for lab results before reporting suspected cases",
        ],

        "infection_control": [
            "Airborne precautions — negative pressure room, N95 respirator",
            "Eye protection for healthcare workers",
            "Patient remains infectious for 4 days after rash onset",
            "Susceptible healthcare workers should NOT care for measles patients",
            "Exposed patients: place in airborne isolation immediately",
            "Virus can remain airborne up to 2 hours after patient leaves room",
        ],

        "pep": {
            "window": "Within 72 hours of exposure (MMR vaccine) or 6 days (IG)",
            "options": [
                {
                    "agent": "MMR vaccine",
                    "population": "All susceptible individuals ≥12 months",
                    "dose": "Standard 2-dose series",
                    "timing": "Within 72 hours of exposure",
                    "notes": "Preferred for healthy individuals ≥12 months",
                },
                {
                    "agent": "Immunoglobulin (IG)",
                    "population": "Infants <12 months, pregnant, immunocompromised",
                    "dose": "0.5 mL/kg IM (max 15 mL) for immunocompromised",
                    "timing": "Within 6 days of exposure",
                    "notes": "0.25 mL/kg standard; 0.5 mL/kg for immunocompromised",
                },
            ],
        },

        "treatment": [
            "Supportive care — no antiviral treatment approved",
            "Vitamin A supplementation: WHO recommends for all children with measles",
            "  - Age 6–11 months: 100,000 IU/day × 2 days",
            "  - Age ≥12 months: 200,000 IU/day × 2 days",
            "Hydration and fever management",
            "Antibiotics only if secondary bacterial infection confirmed",
            "Ribavirin: investigational, no established efficacy",
        ],

        "checklist": [
            ("Report to local health dept", "Same business day", "critical"),
            ("Place in airborne isolation", "Immediately", "critical"),
            ("Obtain serology + RT-PCR", "Before discharge", "critical"),
            ("Identify all close contacts", "Within 24 hours", "high"),
            ("Assess contact vaccination status", "Within 24 hours", "high"),
            ("Administer MMR/IG to susceptibles", "Within 72 hours", "high"),
            ("Notify exposed healthcare workers", "Immediately", "high"),
            ("Complete CDPH case report form", "Within 24 hours", "medium"),
        ],

        "cdph_url": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/measles.aspx",
        "cdc_url": "https://www.cdc.gov/measles/hcp/index.html",
    },

    "Tuberculosis": {
        "color": "#92400E",
        "icd10": "A15–A19",
        "pathogen": "Mycobacterium tuberculosis",
        "transmission": "Airborne — droplet nuclei (R0: 0.5–3 in high-income settings)",
        "incubation": "2–12 weeks to positive TST/IGRA; years to active disease",
        "contagious_period": "Pulmonary/laryngeal TB — until 2 negative sputum smears on treatment",
        "ca_reportable": True,
        "report_within": "1 business day",
        "notifiable": "Report to local health dept within 1 business day",

        "risk_factors": [
            "Foreign-born from high-burden countries (accounts for 85% of CA cases)",
            "HIV infection (21x higher risk of progression to active disease)",
            "Recent TB infection (within 2 years)",
            "Diabetes mellitus (2–3x higher risk)",
            "People experiencing homelessness",
            "Incarcerated individuals",
            "Agricultural/migrant workers",
            "TNF-alpha inhibitors and other immunosuppressants",
            "Silicosis, end-stage renal disease, malnutrition",
            "Age <5 years or >65 years",
        ],

        "clinical_presentation": {
            "prodrome": [
                "Cough >3 weeks — most common symptom",
                "Hemoptysis (coughing blood)",
                "Unexplained weight loss (>5% body weight)",
                "Night sweats",
                "Fever — typically low-grade, afternoon",
                "Fatigue, malaise",
                "Chest pain (pleuritic if pleural involvement)",
            ],
            "rash": [
                "No rash — systemic symptoms predominate",
                "Lymphadenopathy (scrofula) if extrapulmonary",
                "Erythema nodosum in primary TB",
            ],
            "complications": [
                "Respiratory failure (cavitary disease)",
                "Hemoptysis — major complication",
                "Pneumothorax",
                "Miliary TB (hematogenous spread) — life-threatening",
                "TB meningitis — high mortality/morbidity",
                "Pott's disease (spinal TB)",
                "Drug-resistant TB (MDR-TB, XDR-TB)",
            ],
        },

        "diagnosis": [
            "IGRA (QuantiFERON-TB Gold) — preferred over TST in adults",
            "TST (Mantoux) — acceptable, especially in children",
            "Chest X-ray: upper lobe infiltrates, cavitation, hilar adenopathy",
            "Sputum AFB smear × 3 (early morning) if CXR abnormal",
            "Sputum culture (gold standard) — results in 2–6 weeks",
            "Nucleic acid amplification test (NAAT/Xpert MTB/RIF) — rapid, sensitive",
            "Drug susceptibility testing (DST) on all positive cultures",
            "Positive IGRA/TST alone = LTBI (not active disease)",
        ],

        "infection_control": [
            "Airborne precautions — negative pressure room, N95 respirator",
            "Maintain isolation until: clinical improvement + 3 negative sputum AFB smears",
            "Minimum 2 weeks effective therapy before removing precautions",
            "Contact investigation for all confirmed pulmonary cases",
            "Directly Observed Therapy (DOT) — standard of care in California",
            "Report to local TB control program — case management required",
        ],

        "pep": {
            "window": "LTBI treatment within 2 years of exposure",
            "options": [
                {
                    "agent": "Isoniazid (INH) + Rifapentine (3HP)",
                    "population": "Preferred for LTBI in adults and children ≥2 years",
                    "dose": "Weekly × 12 doses (3 months)",
                    "timing": "Start after ruling out active TB",
                    "notes": "CDPH preferred regimen — highest completion rates",
                },
                {
                    "agent": "Isoniazid (INH) 9 months",
                    "population": "Alternative — especially children, HIV+",
                    "dose": "Daily × 9 months",
                    "timing": "After ruling out active TB",
                    "notes": "Pyridoxine (B6) supplement recommended",
                },
                {
                    "agent": "Rifampin 4 months",
                    "population": "INH intolerant, INH-resistant exposure",
                    "dose": "Daily × 4 months",
                    "timing": "After ruling out active TB",
                    "notes": "Check drug interactions (rifampin induces CYP450)",
                },
            ],
        },

        "treatment": [
            "Active TB: Standard 4-drug RIPE regimen",
            "  Intensive phase (2 months): Rifampin + Isoniazid + Pyrazinamide + Ethambutol",
            "  Continuation phase (4 months): Rifampin + Isoniazid",
            "DOT required in California for all active TB cases",
            "Monitor LFTs monthly — hepatotoxicity risk (INH, RIF, PZA)",
            "Pyridoxine (B6) 25–50 mg daily to prevent INH neuropathy",
            "Drug susceptibility testing guides treatment in all cases",
            "MDR-TB: refer to CDPH TB Control Branch immediately",
        ],

        "checklist": [
            ("Report to local health dept", "Within 1 business day", "critical"),
            ("Place in airborne isolation", "Immediately if suspected", "critical"),
            ("Obtain sputum AFB × 3 + NAAT", "Before starting treatment", "critical"),
            ("Order chest X-ray", "Same day", "critical"),
            ("Drug susceptibility testing", "On positive culture", "high"),
            ("Enroll in DOT program", "At treatment initiation", "high"),
            ("Contact investigation", "Within 3 business days", "high"),
            ("HIV testing (if status unknown)", "Same day", "high"),
            ("Assess for MDR/XDR risk", "At case initiation", "medium"),
            ("CDPH case report form", "Within 1 business day", "medium"),
        ],

        "cdph_url": "https://www.cdph.ca.gov/Programs/CID/DCDC/pages/tuberculosis.aspx",
        "cdc_url": "https://www.cdc.gov/tb/hcp/clinical-overview/index.html",
    },

    "Hantavirus": {
        "color": "#0891B2",
        "icd10": "B33.4",
        "pathogen": "Sin Nombre virus (SNV) — Hantavirus genus; Andes virus in travel cases",
        "transmission": "Inhalation of aerosolized rodent excreta — NOT person-to-person (SNV)",
        "incubation": "1–5 weeks (average 2–4 weeks)",
        "contagious_period": "Not transmissible person-to-person (Sin Nombre virus)",
        "ca_reportable": True,
        "report_within": "Immediately",
        "notifiable": "Immediately to local health dept + CDPH + CDC",

        "risk_factors": [
            "Rodent exposure — especially deer mice (Peromyscus maniculatus)",
            "Cleaning/disturbing enclosed spaces with rodent activity",
            "Rural/agricultural settings, cabins, barns, sheds",
            "Camping in endemic areas (Western US, especially Southwest)",
            "Construction/renovation work disturbing rodent habitats",
            "Recent travel to South America (Andes virus — person-to-person possible)",
        ],

        "clinical_presentation": {
            "prodrome": [
                "Fever 101–104°F — abrupt onset",
                "Severe myalgia (large muscle groups — thighs, hips, back)",
                "Fatigue, malaise",
                "Headache",
                "Gastrointestinal symptoms: nausea, vomiting, abdominal pain, diarrhea",
                "Dizziness",
                "Duration 3–5 days before cardiopulmonary phase",
            ],
            "rash": [
                "No rash in most cases",
                "Conjunctival injection possible",
                "Petechiae rare",
            ],
            "complications": [
                "Hantavirus Pulmonary Syndrome (HPS) — case fatality 35–40%",
                "Rapid pulmonary edema — can progress to respiratory failure in hours",
                "Cardiogenic shock — major cause of death",
                "Hypoxemia requiring mechanical ventilation",
                "ARDS",
                "Hemodynamic compromise — ECMO may be required",
            ],
        },

        "diagnosis": [
            "HIGH clinical suspicion required — diagnosis often delayed",
            "Serology: Hantavirus IgM/IgG (positive at symptom onset in HPS)",
            "  Contact CDPH Viral and Rickettsial Disease Lab for testing",
            "RT-PCR: blood/tissue — available through CDPH/CDC",
            "CBC: thrombocytopenia, hemoconcentration, left shift, immunoblasts",
            "  Thrombocytopenia + immunoblasts on smear is highly suggestive",
            "CXR/CT: bilateral interstitial infiltrates — perihilar, lower lobe predominant",
            "Echocardiogram: low EF in cardiac phase",
            "Do NOT delay treatment while awaiting confirmation",
        ],

        "infection_control": [
            "Standard precautions sufficient for Sin Nombre virus (US cases)",
            "No person-to-person transmission with SNV",
            "Airborne precautions for Andes virus (South American cases)",
            "Healthcare workers: standard PPE unless Andes virus suspected",
            "Rodent cleanup: N95 respirator + gloves + Tyvek suit",
            "Ventilate space 30 minutes before cleanup",
            "Wet-mop or spray — never dry sweep rodent droppings",
        ],

        "pep": {
            "window": "No established PEP regimen",
            "options": [
                {
                    "agent": "No approved PEP",
                    "population": "All exposed individuals",
                    "dose": "Monitor for symptoms × 6 weeks",
                    "timing": "Immediately after exposure",
                    "notes": "Educate on symptom recognition. Seek care immediately if fever + myalgia develop.",
                },
                {
                    "agent": "Ribavirin (investigational)",
                    "population": "Consider for high-risk Andes virus exposure only",
                    "dose": "Consult CDC/CDPH for protocol",
                    "timing": "As early as possible",
                    "notes": "IV ribavirin showed some benefit in Andes virus — not SNV. Contact CDC Emergency Operations.",
                },
            ],
        },

        "treatment": [
            "NO approved antiviral for HPS — supportive care is mainstay",
            "Early ICU admission — deterioration can be rapid",
            "Supplemental oxygen → mechanical ventilation as needed",
            "Cautious fluid management — avoid volume overload (worsens pulmonary edema)",
            "Vasopressors for cardiogenic shock (norepinephrine preferred)",
            "ECMO: consider early in severe cardiogenic shock — case series show benefit",
            "Ribavirin: no proven benefit for SNV-HPS; may consider for Andes virus",
            "Contact CDC Emergency Operations Center: 770-488-7100",
            "Consult with CDPH Viral and Rickettsial Disease Lab immediately",
        ],

        "checklist": [
            ("Report to local health dept", "Immediately", "critical"),
            ("Notify CDPH + CDC", "Immediately", "critical"),
            ("ICU admission if HPS suspected", "Immediately", "critical"),
            ("Obtain hantavirus serology + CBC", "Immediately", "critical"),
            ("Contact CDPH lab for RT-PCR", "Same day", "critical"),
            ("Echocardiogram", "Immediately if hemodynamically unstable", "high"),
            ("Obtain rodent exposure history", "Immediately", "high"),
            ("Environmental investigation", "Coordinate with local HD", "high"),
            ("Monitor fluid balance carefully", "Ongoing", "high"),
            ("Consider ECMO consult", "Early if EF < 45%", "medium"),
        ],

        "cdph_url": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Hantavirus.aspx",
        "cdc_url": "https://www.cdc.gov/hantavirus/hcp/clinical-overview/index.html",
    },

    "Ebola": {
        "color": "#4C1D95",
        "icd10": "A98.4",
        "pathogen": "Ebola virus (Filoviridae) — Zaire, Sudan, Bundibugyo, Taï Forest species",
        "transmission": "Direct contact with blood/body fluids of symptomatic person or deceased",
        "incubation": "2–21 days (average 8–10 days)",
        "contagious_period": "From symptom onset — NOT contagious during incubation",
        "ca_reportable": True,
        "report_within": "Immediately",
        "notifiable": "Immediately to local HD + CDPH + CDC Emergency Operations",

        "risk_factors": [
            "Travel to active outbreak area within 21 days",
            "Direct contact with blood/body fluids of confirmed Ebola patient",
            "Healthcare workers caring for Ebola patients without adequate PPE",
            "Participation in burial rituals with direct body contact",
            "Contact with infected animals (fruit bats, non-human primates)",
            "Laboratory personnel handling Ebola specimens",
        ],

        "clinical_presentation": {
            "prodrome": [
                "Fever >38.6°C (101.5°F) — abrupt onset",
                "Severe headache",
                "Myalgia and arthralgia",
                "Weakness, fatigue",
                "Sore throat",
                "Duration: first 5 days — may resemble flu/malaria",
            ],
            "rash": [
                "Maculopapular rash — appears day 5–7 (may be difficult to see on dark skin)",
                "Hemorrhagic manifestations — late finding in <50% of cases",
                "Unexplained bleeding or bruising",
                "Bloodshot eyes (conjunctival injection)",
                "Hiccups — late sign, associated with poor prognosis",
            ],
            "complications": [
                "Severe hemorrhage — GI, gingival, injection sites",
                "Disseminated intravascular coagulation (DIC)",
                "Multi-organ failure — liver, kidneys, CNS",
                "Electrolyte disturbances — severe hypokalemia, hyponatremia",
                "Septic shock",
                "Case fatality rate: 25–90% depending on species/supportive care quality",
            ],
        },

        "diagnosis": [
            "IMMEDIATELY isolate and notify before any diagnostic workup",
            "Risk assessment: travel history to outbreak area within 21 days is essential",
            "Call CDC Emergency Operations Center: 770-488-7100",
            "Coordinate ALL testing through CDPH + CDC — standard labs inadequate",
            "RT-PCR (blood): positive within 3 days of symptom onset",
            "ELISA serology — IgM/IgG available at CDC",
            "Antigen capture ELISA — most sensitive in acute phase",
            "Viral culture — BSL-4 facility only",
            "Do NOT process specimens in standard clinical lab",
        ],

        "infection_control": [
            "FULL Ebola PPE required — trained personnel only",
            "Trained PPE donning/doffing with buddy system and observer",
            "Double gloves, fluid-resistant gown, impermeable apron",
            "Full face shield, N95 + face shield (or PAPR)",
            "Boot covers, two layers of boot covers",
            "Single patient room — negative pressure preferred",
            "Dedicated equipment — no shared items",
            "All waste treated as Category A infectious substance",
            "Body fluids remain infectious after death — handle with full PPE",
            "Contact CDC/state for deployment of Ebola Assessment Hospital team",
        ],

        "pep": {
            "window": "Within 48–72 hours of high-risk exposure",
            "options": [
                {
                    "agent": "rVSV-ZEBOV (Ervebo) vaccine",
                    "population": "Ring vaccination for Zaire Ebolavirus exposure",
                    "dose": "Single dose 1 mL IM",
                    "timing": "Within 48–72 hours of exposure",
                    "notes": "FDA approved. Contact CDC for emergency deployment.",
                },
                {
                    "agent": "Atoltivimab/maftivimab/odesivimab (Inmazeb)",
                    "population": "Treatment — also consider post-exposure",
                    "dose": "Single IV infusion per weight",
                    "timing": "As early as possible after confirmed exposure/infection",
                    "notes": "FDA approved for Zaire Ebolavirus treatment.",
                },
                {
                    "agent": "Monitoring protocol (lower-risk exposure)",
                    "population": "Direct skin contact without PPE breach",
                    "dose": "Temperature monitoring twice daily × 21 days",
                    "timing": "Immediately",
                    "notes": "Immediate isolation and reporting if fever develops.",
                },
            ],
        },

        "treatment": [
            "IMMEDIATE notification of CDPH + CDC Emergency Operations: 770-488-7100",
            "Transfer to designated Ebola Treatment Center",
            "Atoltivimab/maftivimab/odesivimab (Inmazeb) — FDA approved, Zaire Ebolavirus",
            "Ansuvimab (Ebanga) — FDA approved monoclonal antibody",
            "Aggressive supportive care: IV fluids, electrolyte replacement",
            "Treatment of secondary infections",
            "Avoid invasive procedures where possible — bleeding risk",
            "Experimental: remdesivir, ZMapp — consult CDC for protocol",
            "Palliative care if multi-organ failure",
        ],

        "checklist": [
            ("IMMEDIATE isolation — single room", "Before any other action", "critical"),
            ("Call CDPH + CDC EmOps (770-488-7100)", "Immediately", "critical"),
            ("Apply full Ebola PPE", "Before patient contact", "critical"),
            ("Assess travel history (21-day window)", "Immediately", "critical"),
            ("Do NOT send samples to standard lab", "Immediately", "critical"),
            ("Activate hospital Ebola response plan", "Immediately", "critical"),
            ("Contact trace — all exposures since symptom onset", "Within 2 hours", "high"),
            ("Monitor all exposed HCWs × 21 days", "Starting immediately", "high"),
            ("Coordinate transfer to Ebola Treatment Center", "Within 24 hours", "high"),
            ("Brief all exposed healthcare workers on PPE", "Immediately", "high"),
        ],

        "cdph_url": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Ebola.aspx",
        "cdc_url": "https://www.cdc.gov/ebola/hcp/index.html",
    },
}


def get_protocol(disease):
    return PROTOCOLS.get(disease, {})

def get_all_diseases():
    return list(PROTOCOLS.keys())