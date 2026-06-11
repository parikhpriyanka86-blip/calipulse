# ─────────────────────────────────────────────────────────────────────────────
#  PASTE THESE INTO data/diseases.py
#
#  1. Add `clinical_guidance` field to existing Measles and Tuberculosis entries
#     (paste into the dict, before the closing brace)
#  2. Add Hantavirus and Ebola as new DISEASES list entries
#     (paste into the DISEASES list, before the closing bracket)
# ─────────────────────────────────────────────────────────────────────────────

# ══════════════════════════════════════════════════════════════════════════════
#  CLINICAL GUIDANCE — ADD TO MEASLES ENTRY (before the closing brace)
# ══════════════════════════════════════════════════════════════════════════════
MEASLES_CLINICAL_GUIDANCE = {
    "icd10": "B05",
    "report_within": "Within 1 hour to local health department",
    "isolation": "Airborne precautions — negative pressure room, N95 respirator for HCWs. Patient infectious 4 days before to 4 days after rash onset. Susceptible HCWs must NOT care for measles patients.",
    "infection_control": [
        "IMMEDIATELY place in airborne isolation (negative pressure room)",
        "All HCWs must wear N95 respirator — regular surgical mask is NOT sufficient",
        "Eye protection required for all patient contact",
        "Patient remains contagious 4 days before to 4 days after rash onset",
        "Virus can survive in air for up to 2 hours after patient leaves room",
        "Susceptible healthcare workers (no documented 2-dose MMR) must NOT enter room",
        "Call ahead before clinic visit to prevent spread to waiting areas",
        "Do NOT wait for lab confirmation before reporting suspected cases",
    ],
    "pep": {
        "window": "MMR vaccine within 72 hours of exposure OR immune globulin within 6 days",
        "options": [
            {
                "agent": "MMR Vaccine",
                "population": "All susceptible individuals ≥12 months old",
                "dose": "Standard MMR dose — 1 dose SC",
                "timing": "Within 72 hours of exposure for maximum effectiveness",
                "notes": "Preferred for healthy individuals ≥12 months. Even if >72 hrs, vaccinate to prevent future exposure.",
            },
            {
                "agent": "Immune Globulin (IG)",
                "population": "Infants <12 months, pregnant without immunity, severely immunocompromised",
                "dose": "Standard: 0.5 mL/kg IM (max 15 mL). Immunocompromised: 0.5 mL/kg (same max).",
                "timing": "Within 6 days of exposure",
                "notes": "Not a substitute for MMR — vaccinate later when eligible. IG protects for this exposure only.",
            },
        ],
    },
    "treatment_clinical": [
        "No specific antiviral treatment approved for measles",
        "Vitamin A supplementation — reduces severity and mortality",
        "  Children 6–11 months: 100,000 IU/day × 2 days",
        "  Children ≥12 months: 200,000 IU/day × 2 days",
        "  Adults with severe measles: 200,000 IU/day × 2 days",
        "Supportive care: antipyretics, hydration, rest",
        "Antibiotics ONLY for confirmed secondary bacterial pneumonia or otitis media",
        "Ribavirin: investigational — no established efficacy for measles",
        "Hospitalization criteria: pneumonia, encephalitis, severe dehydration, immunocompromised",
    ],
    "checklist": [
        ("Report to local health dept within 1 hour", "Immediately", "critical"),
        ("Place in airborne isolation", "Before any other action", "critical"),
        ("Notify all exposed HCWs", "Same day", "critical"),
        ("Obtain measles IgM serology + RT-PCR", "Before discharge", "critical"),
        ("Identify all close contacts (4 days before rash)", "Within 24 hours", "high"),
        ("Assess contact MMR vaccination status", "Within 24 hours", "high"),
        ("Administer MMR to susceptible contacts", "Within 72 hours of exposure", "high"),
        ("Administer IG to high-risk contacts", "Within 6 days of exposure", "high"),
        ("Quarantine unvaccinated contacts days 5–21", "Immediately", "high"),
        ("Complete CDPH case report form", "Within 24 hours", "medium"),
        ("Vitamin A for hospitalized children", "At admission", "medium"),
    ],
}

# ══════════════════════════════════════════════════════════════════════════════
#  CLINICAL GUIDANCE — ADD TO TUBERCULOSIS ENTRY (before the closing brace)
# ══════════════════════════════════════════════════════════════════════════════
TB_CLINICAL_GUIDANCE = {
    "icd10": "A15–A19",
    "report_within": "Within 1 working day to local health department",
    "isolation": "Airborne precautions until: clinical improvement + 3 consecutive negative AFB sputum smears. Minimum 2 weeks of effective therapy before removing precautions.",
    "infection_control": [
        "Airborne precautions — negative pressure room, N95 respirator for all HCWs",
        "Maintain isolation until 3 consecutive negative AFB sputum smears collected on different days",
        "Minimum 2 weeks of effective therapy before removing airborne precautions",
        "N95 must be fit-tested annually — surgical masks are NOT sufficient",
        "Limit patient transport — if necessary, patient wears surgical mask during transport",
        "Contact investigation required for all confirmed pulmonary/laryngeal TB cases",
        "Do NOT perform aerosol-generating procedures (bronchoscopy, sputum induction) without airborne precautions",
        "Directly Observed Therapy (DOT) is standard of care in California — required by CDPH",
    ],
    "pep": {
        "window": "LTBI treatment within 2 years of significant exposure — after ruling out active TB",
        "options": [
            {
                "agent": "Isoniazid (INH) + Rifapentine (3HP) — CDPH preferred",
                "population": "Adults and children ≥2 years with LTBI",
                "dose": "Weekly × 12 doses (3 months total)",
                "timing": "After ruling out active TB disease (CXR + symptom review)",
                "notes": "Highest completion rates of all LTBI regimens. Pyridoxine (B6) recommended. Drug interactions: rifapentine induces CYP450.",
            },
            {
                "agent": "Isoniazid (INH) — 9 months",
                "population": "Alternative — especially children, HIV-positive, pregnancy",
                "dose": "Daily × 270 doses (9 months)",
                "timing": "After ruling out active TB",
                "notes": "Pyridoxine (B6) 25–50 mg daily. Monitor LFTs monthly. Hepatotoxicity risk increases with age and alcohol use.",
            },
            {
                "agent": "Rifampin — 4 months",
                "population": "INH intolerant or INH-resistant exposure",
                "dose": "Daily × 4 months",
                "timing": "After ruling out active TB",
                "notes": "Check drug interactions — rifampin strongly induces CYP450 (affects anticoagulants, antiretrovirals, hormonal contraceptives). NOT for HIV patients on most ART regimens.",
            },
        ],
    },
    "treatment_clinical": [
        "Active TB disease — Standard RIPE 4-drug regimen",
        "  Intensive phase (2 months): Rifampin + Isoniazid + Pyrazinamide + Ethambutol daily",
        "  Continuation phase (4 months): Rifampin + Isoniazid daily",
        "  Total duration: minimum 6 months for drug-susceptible pulmonary TB",
        "Directly Observed Therapy (DOT) — required for all active TB cases in California",
        "Drug Susceptibility Testing (DST) on all positive cultures — guides regimen",
        "Monitor LFTs at baseline and monthly — hepatotoxicity risk (INH, RIF, PZA)",
        "Pyridoxine (B6) 25–50 mg daily with INH to prevent peripheral neuropathy",
        "MDR-TB (resistant to INH + RIF): contact CDPH TB Control Branch immediately",
        "XDR-TB: contact CDC and CDPH immediately — requires specialized treatment center",
        "Extrapulmonary TB: treatment duration may be extended to 9–12 months",
    ],
    "checklist": [
        ("Report to local health dept", "Within 1 working day", "critical"),
        ("Place in airborne isolation", "Immediately on suspicion", "critical"),
        ("Obtain sputum AFB smear × 3 + NAAT/Xpert", "Before treatment initiation", "critical"),
        ("Chest X-ray", "Same day", "critical"),
        ("HIV test if status unknown", "Same day", "high"),
        ("Drug susceptibility testing", "On first positive culture", "high"),
        ("Enroll in DOT program through local HD", "At treatment start", "high"),
        ("Contact investigation (index case)", "Within 3 business days", "high"),
        ("Assess for MDR/XDR risk factors", "At case initiation", "high"),
        ("Baseline LFTs, CBC, creatinine", "Before treatment", "medium"),
        ("CDPH case report form", "Within 1 working day", "medium"),
        ("Monthly clinical monitoring + LFTs", "Throughout treatment", "medium"),
    ],
}

# ══════════════════════════════════════════════════════════════════════════════
#  NEW DISEASE ENTRY: HANTAVIRUS
#  Paste into DISEASES list in diseases.py
# ══════════════════════════════════════════════════════════════════════════════
HANTAVIRUS_DISEASE = {
    "id": "hantavirus",
    "name": "Hantavirus",
    "scientific_name": "Sin Nombre virus (Hantavirus genus)",
    "category": "Environmental / Zoonotic",
    "emoji": "🐭",
    "color": "#0891B2",
    "severity": "Severe — HPS case fatality 35–40%",
    "vaccine_available": False,
    "reportable_ca": True,
    "last_updated": "March 2026",

    "at_a_glance": {
        "Transmission": "Inhaling aerosolized rodent excreta — NOT person to person (SNV)",
        "Incubation": "1–5 weeks (average 2–4 weeks)",
        "Contagious Period": "NOT transmissible person-to-person (Sin Nombre virus)",
        "Vaccine": "No vaccine available",
    },

    "hero_stat": "Case fatality rate 35–40% once HPS develops",
    "hero_context": "~40 US cases/year · CA cases are rare but sporadic · Yosemite 2012: 10 cases, 3 deaths",

    "overview": (
        "Hantavirus Pulmonary Syndrome (HPS) is a severe, potentially fatal respiratory disease "
        "caused by Sin Nombre virus (SNV), carried by deer mice (Peromyscus maniculatus). "
        "Humans are infected by breathing in aerosolized particles of infected rodent urine, droppings, or saliva — "
        "typically when cleaning enclosed spaces with rodent activity. "
        "Unlike the Andes virus strain circulating in South America, Sin Nombre virus does NOT spread person to person. "
        "HPS has a 35–40% case fatality rate. There is no vaccine or approved antiviral treatment. "
        "California cases are rare but sporadic — the last significant CA outbreak was Yosemite Valley in 2012 "
        "(10 cases, 3 deaths linked to tent cabin construction). "
        "Report any suspected case immediately to CDPH."
    ),

    "case_data": {
        "type": "bar",
        "title": "US Hantavirus Pulmonary Syndrome Cases by Year (CDC)",
        "x": ["2016","2017","2018","2019","2020","2021","2022","2023","2024"],
        "y": [31, 42, 29, 38, 33, 27, 41, 37, 43],
        "color": "#0891B2",
        "note": "Source: CDC HPS surveillance. ~40 cases/year nationally. Western US accounts for ~95% of cases.",
    },

    "symptoms_common": [
        "Fever 101–104°F — abrupt onset",
        "Severe myalgia — large muscle groups (thighs, hips, lower back)",
        "Profound fatigue and malaise",
        "Headache",
        "Nausea, vomiting, abdominal pain, diarrhea (50–70% of cases)",
        "Dizziness",
        "Duration 3–5 days before cardiopulmonary phase — may appear to improve then rapidly worsen",
    ],
    "symptoms_severe": [
        "Hantavirus Pulmonary Syndrome (HPS) — abrupt onset of cough and shortness of breath",
        "Rapid progression to respiratory failure — can deteriorate within hours",
        "Severe pulmonary edema (fluid in lungs)",
        "Cardiogenic shock — low cardiac output, hypotension",
        "ARDS requiring mechanical ventilation",
        "Thrombocytopenia + immunoblasts on blood smear — highly suggestive finding",
        "Death from cardiogenic shock or respiratory failure — 35–40% CFR",
    ],
    "when_to_seek_care": (
        "CALL 911 IMMEDIATELY if fever + myalgia + shortness of breath develop within 6 weeks of potential "
        "rodent exposure. Deterioration can be extremely rapid — do not wait. "
        "Inform the ER of potential hantavirus exposure so they can notify CDPH immediately."
    ),

    "transmission_routes": [
        "Inhaling aerosolized urine, droppings, or saliva from infected deer mice",
        "Disturbing rodent-infested areas: cleaning enclosed spaces, cabins, sheds, barns",
        "Handling infected rodents without gloves",
        "NOT transmitted person to person (Sin Nombre virus)",
        "NOT transmitted by mosquitoes, ticks, or other insects",
        "Andes virus (South America only): limited person-to-person transmission reported",
    ],
    "transmission_detail": (
        "Sin Nombre virus (the US strain) is carried by deer mice (Peromyscus maniculatus). "
        "The virus is shed in rodent urine, droppings, and saliva. When these materials dry and are disturbed, "
        "the virus becomes aerosolized. Inhalation is the primary route of infection. "
        "The virus does NOT spread between people in the US. "
        "High-risk activities include opening and cleaning long-closed buildings, "
        "working in areas with visible rodent infestation, and camping in endemic areas."
    ),

    "high_risk_groups": [
        "People cleaning or disturbing enclosed spaces with rodent activity (cabins, barns, sheds)",
        "Agricultural and construction workers in rural Western US",
        "Campers in endemic areas (especially Sierra Nevada, Southwest)",
        "People with occupational rodent exposure",
        "Hikers and outdoor enthusiasts in areas with deer mouse populations",
        "Anyone exposed to rodent-infested environments in Western US",
    ],

    "prevention": [
        "Ventilate closed spaces for at least 30 minutes before entering",
        "Wear N95 respirator + disposable gloves + Tyvek suit during cleanup",
        "NEVER dry sweep or vacuum rodent droppings — spray with bleach solution first",
        "Spray droppings/nests with 10% bleach solution, let soak 5 minutes, then wet-mop",
        "Seal all openings where rodents can enter buildings",
        "Store food and pet food in rodent-proof containers",
        "When camping: do not sleep on the ground, keep food sealed, avoid rodent areas",
        "Report any signs of rodent infestation to property management or exterminator",
    ],

    "treatment": [
        "NO approved antiviral treatment for HPS caused by Sin Nombre virus",
        "ICU admission — early, before respiratory deterioration occurs",
        "Supplemental O2 → intubation and mechanical ventilation as needed",
        "CAUTIOUS fluid management — fluid overload worsens pulmonary edema",
        "Vasopressors for cardiogenic shock — norepinephrine preferred",
        "ECMO (Extracorporeal Membrane Oxygenation) — consider early for severe cardiogenic shock",
        "Ribavirin: no proven benefit for SNV-HPS (consider for Andes virus only)",
        "Contact CDC Emergency Operations Center: 770-488-7100 immediately",
        "Contact CDPH Viral and Rickettsial Disease Lab for diagnostic support",
    ],
    "treatment_note": (
        "HPS is a medical emergency. Supportive care is the mainstay — there is no approved antiviral. "
        "ECMO has shown benefit in case series for severe cardiogenic shock. "
        "Early ICU admission before respiratory failure is critical — outcomes worsen rapidly once ARDS develops."
    ),

    "current_situation": (
        "Hantavirus remains endemic in the Western United States. "
        "Approximately 40 US cases are reported annually, with ~95% occurring west of the Mississippi. "
        "California cases are rare but sporadic — risk is present whenever deer mice populations are high. "
        "There is no current county-level outbreak in California as of March 2026. "
        "The 2012 Yosemite outbreak (10 cases, 3 deaths in tent cabin visitors) was linked to "
        "construction that disturbed rodent habitats. "
        "CDPH maintains active surveillance and investigates all suspected cases."
    ),
    "ca_situation": (
        "California has sporadic hantavirus cases — typically 1–5 per year in rural areas. "
        "High-risk areas include the Sierra Nevada foothills, Central Valley agricultural areas, "
        "and rural counties. No active county-level outbreak as of March 2026. "
        "Any suspected case must be reported IMMEDIATELY to the local health department and CDPH. "
        "CDPH Viral and Rickettsial Disease Lab provides confirmatory testing."
    ),

    "cdc_link": "https://www.cdc.gov/hantavirus/hcp/clinical-overview/index.html",
    "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Hantavirus.aspx",
    "ca_reporting_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Reportable-Disease-and-Conditions.aspx",

    "clinical_guidance": {
        "icd10": "B33.4",
        "report_within": "Immediately to local health department + CDPH + CDC",
        "isolation": "Standard precautions sufficient for Sin Nombre virus (US). Airborne precautions if Andes virus suspected (South American travel). No person-to-person transmission risk with SNV.",
        "infection_control": [
            "Standard precautions sufficient for Sin Nombre virus — NOT an airborne risk in hospital",
            "If Andes virus suspected (South American travel), use airborne precautions",
            "Standard PPE: gloves, gown, eye protection for all patient contact",
            "For environmental cleanup: N95 + gloves + Tyvek suit + eye protection",
            "Ventilate space 30 minutes before cleanup of rodent-infested areas",
            "NEVER dry sweep or vacuum rodent droppings — always wet-mop with bleach",
            "Notify CDPH Viral and Rickettsial Disease Lab immediately for testing coordination",
            "Do NOT process specimens in standard virology without BSL-3 capability",
        ],
        "pep": {
            "window": "No established PEP regimen — monitor symptoms for 6 weeks",
            "options": [
                {
                    "agent": "Monitoring (standard exposure)",
                    "population": "All people with potential rodent exposure",
                    "dose": "Temperature monitoring twice daily × 6 weeks after last exposure",
                    "timing": "Immediately after exposure",
                    "notes": "Educate on symptoms. Seek emergency care immediately if fever + myalgia + respiratory symptoms develop. Inform ER of potential hantavirus exposure.",
                },
                {
                    "agent": "Ribavirin (investigational — Andes virus only)",
                    "population": "High-risk Andes virus exposure (South America travel) only",
                    "dose": "Consult CDC Emergency Operations: 770-488-7100",
                    "timing": "As early as possible after confirmed Andes virus exposure",
                    "notes": "IV ribavirin showed benefit in Andes virus cases — NOT for Sin Nombre virus. Do not use without CDC consultation.",
                },
            ],
        },
        "treatment_clinical": [
            "Medical EMERGENCY — ICU admission before respiratory failure develops",
            "No approved antiviral treatment for Sin Nombre virus HPS",
            "Supplemental oxygen — titrate to SpO2 ≥95%",
            "Mechanical ventilation for respiratory failure — lung-protective strategy",
            "CAUTIOUS fluid management — fluid overload worsens pulmonary edema significantly",
            "  Avoid aggressive IV fluid resuscitation",
            "Vasopressors for cardiogenic shock — norepinephrine first line",
            "Echocardiogram IMMEDIATELY if hemodynamically unstable",
            "ECMO: consider early consultation if EF <45% or refractory shock",
            "  Case series show significantly improved survival with early ECMO",
            "Ribavirin: no benefit for SNV-HPS — do not use routinely",
            "Contact CDC Emergency Operations Center: 770-488-7100",
            "Contact CDPH Viral and Rickettsial Disease Lab for diagnostic guidance",
        ],
        "checklist": [
            ("Report to local health dept + CDPH + CDC", "Immediately", "critical"),
            ("ICU admission", "Immediately on suspicion", "critical"),
            ("Obtain hantavirus IgM/IgG serology", "Immediately", "critical"),
            ("Contact CDPH lab for RT-PCR coordination", "Same day", "critical"),
            ("CBC with differential — look for thrombocytopenia + immunoblasts", "Immediately", "critical"),
            ("Chest X-ray / CT", "Immediately", "critical"),
            ("Echocardiogram if hemodynamically unstable", "Immediately", "high"),
            ("Obtain detailed rodent exposure history", "Within 1 hour", "high"),
            ("Cautious fluid management — restrict IV fluids", "Ongoing", "high"),
            ("ECMO consult if EF <45% or refractory shock", "Early", "high"),
            ("Environmental investigation with local health dept", "Within 24 hours", "medium"),
            ("Contact investigation for Andes virus cases (person-to-person risk)", "Within 24 hours", "medium"),
        ],
    },
}

# ══════════════════════════════════════════════════════════════════════════════
#  NEW DISEASE ENTRY: EBOLA
#  Paste into DISEASES list in diseases.py
# ══════════════════════════════════════════════════════════════════════════════
EBOLA_DISEASE = {
    "id": "ebola",
    "name": "Ebola Virus Disease",
    "scientific_name": "Ebola virus (Filoviridae — Zaire, Sudan, Bundibugyo species)",
    "category": "Emerging Infectious Disease",
    "emoji": "⚠️",
    "color": "#4C1D95",
    "severity": "Critical — CFR 25–90% depending on strain and supportive care",
    "vaccine_available": True,
    "reportable_ca": True,
    "last_updated": "March 2026",

    "at_a_glance": {
        "Transmission": "Direct contact with blood/body fluids of symptomatic person",
        "Incubation": "2–21 days (average 8–10 days)",
        "Contagious Period": "From symptom onset — NOT contagious during incubation",
        "Vaccine": "Ervebo (rVSV-ZEBOV) — FDA approved for Zaire Ebolavirus",
    },

    "hero_stat": "Case fatality rate 25–90% without supportive care",
    "hero_context": "2014–2016 West Africa outbreak: 28,616 cases · 11,310 deaths · Largest outbreak in history",

    "overview": (
        "Ebola Virus Disease (EVD) is a rare but severe and often fatal illness caused by Ebola virus, "
        "a member of the Filoviridae family. There are five species — Zaire Ebolavirus causes the highest "
        "mortality and is responsible for most major outbreaks. "
        "Ebola spreads through direct contact with blood or body fluids of a sick or deceased person, "
        "or through contaminated objects. It is NOT airborne. "
        "The 2014–2016 West Africa outbreak was the largest in history. "
        "Two FDA-approved treatments (Inmazeb, Ebanga) and one FDA-approved vaccine (Ervebo) now exist for Zaire Ebolavirus. "
        "In the US, any suspected case requires IMMEDIATE isolation and notification of CDPH and CDC."
    ),

    "case_data": {
        "type": "bar",
        "title": "Major Ebola Outbreaks — Cases (WHO)",
        "x": ["DRC 1976", "Uganda 2000", "DRC 2007", "W.Africa 2014", "DRC 2018", "Uganda 2022", "DRC 2024"],
        "y": [318, 425, 264, 28616, 3481, 142, 67],
        "color": "#4C1D95",
        "note": "Source: WHO. West Africa 2014-16 remains the largest outbreak. DRC continues to experience periodic outbreaks.",
    },

    "symptoms_common": [
        "Fever >38.6°C (101.5°F) — abrupt onset",
        "Severe headache",
        "Myalgia and arthralgia — muscle and joint pain",
        "Profound weakness and fatigue",
        "Sore throat",
        "Loss of appetite, abdominal pain",
        "Nausea and vomiting",
        "Diarrhea (may become bloody in later stages)",
    ],
    "symptoms_severe": [
        "Hemorrhagic manifestations — occur in <50% of cases (late finding)",
        "Unexplained bleeding or bruising — from injection sites, gums, nose",
        "Maculopapular rash (day 5–7) — may be difficult to see on dark skin",
        "Hiccups — late sign, associated with poor prognosis",
        "Conjunctival injection (bloodshot eyes)",
        "Multi-organ failure — liver, kidneys, CNS",
        "Septic shock and DIC",
        "Death — from fluid loss, hemorrhage, or multi-organ failure",
    ],
    "when_to_seek_care": (
        "IMMEDIATELY isolate and call your local health department and CDC (770-488-7100) if a patient has "
        "fever + any hemorrhagic symptom + travel to an Ebola-affected region within 21 days, "
        "OR known direct contact with a confirmed Ebola case. "
        "Do NOT send to a standard ER without advance notification."
    ),

    "transmission_routes": [
        "Direct contact with blood or body fluids (urine, feces, saliva, sweat, vomit, breast milk, semen) of a symptomatic person",
        "Contact with objects contaminated with blood or body fluids (needles, equipment, surfaces)",
        "Contact with infected animals (fruit bats, non-human primates in endemic regions)",
        "Funeral and burial practices involving direct contact with deceased",
        "Healthcare workers without adequate PPE",
        "NOT transmitted through the air (not airborne)",
        "NOT transmitted during incubation period — only from symptom onset",
    ],
    "transmission_detail": (
        "Ebola is transmitted through direct contact with body fluids of symptomatic patients. "
        "It is NOT transmitted through the air like measles or influenza. "
        "A person is NOT infectious during the incubation period. "
        "The virus remains in certain body fluids (semen, ocular fluid) for months after recovery. "
        "Healthcare workers account for a significant proportion of cases in outbreaks due to insufficient PPE."
    ),

    "high_risk_groups": [
        "Healthcare workers caring for Ebola patients without proper PPE",
        "Family members and caregivers in close contact with confirmed cases",
        "People participating in burial rituals with direct contact with deceased",
        "Travelers to active outbreak areas in Central/West Africa",
        "Laboratory workers handling Ebola specimens",
        "People with direct contact with infected animals in endemic areas",
    ],

    "prevention": [
        "Ervebo vaccine (rVSV-ZEBOV) — FDA approved, ring vaccination strategy",
        "Full Ebola PPE for all healthcare workers — trained donning/doffing required",
        "Avoid contact with blood/body fluids of sick or deceased persons",
        "Avoid direct contact with wild animals in endemic regions",
        "Safe burial practices",
        "Hand hygiene with soap and water or alcohol-based sanitizer",
        "Avoid travel to active outbreak areas unless essential",
        "Healthcare settings: isolation, cohorting, strict PPE compliance",
    ],

    "treatment": [
        "Atoltivimab + maftivimab + odesivimab (Inmazeb) — FDA approved for Zaire Ebolavirus",
        "Ansuvimab-zykl (Ebanga) — FDA approved monoclonal antibody for Zaire Ebolavirus",
        "Both dramatically improve survival when given early",
        "Aggressive supportive care: IV fluid and electrolyte replacement",
        "Treatment of secondary infections",
        "Manage coagulation abnormalities",
        "Nutritional support",
        "Avoid invasive procedures where possible — bleeding risk",
        "Contact CDC for treatment access and protocol: 770-488-7100",
    ],
    "treatment_note": (
        "Two FDA-approved treatments exist for Zaire Ebolavirus: Inmazeb (triple monoclonal antibody) "
        "and Ebanga (single monoclonal antibody). Both require immediate contact with CDC for access. "
        "Transfer to a designated Ebola Treatment Center is essential."
    ),

    "immunization": {
        "why_important": (
            "Ervebo (rVSV-ZEBOV) is the first FDA-approved Ebola vaccine. "
            "It provides rapid protection — important for post-exposure vaccination. "
            "Ring vaccination (vaccinating contacts of confirmed cases) was highly effective in the "
            "2018–2020 DRC outbreak, contributing to containment. "
            "Vaccination does not replace proper PPE and infection control."
        ),
        "schedules": [
            {
                "group": "Pre-exposure — High-risk individuals",
                "color": "#4C1D95",
                "doses": "1 dose",
                "schedule": "Single dose SC. Full protection develops within 10 days.",
                "effectiveness": "~97.5% against Zaire Ebolavirus in ring vaccination trials",
                "notes": "Available for: healthcare workers in outbreak settings, laboratory workers, travelers to active outbreak areas. Contact CDC for access outside of outbreak settings.",
            },
            {
                "group": "Post-exposure / Ring Vaccination",
                "color": "#6D28D9",
                "doses": "1 dose",
                "schedule": "As soon as possible after exposure — within 48–72 hours",
                "effectiveness": "Highly effective when given promptly after exposure",
                "notes": "Used in ring vaccination strategy — vaccinate all contacts and contacts of contacts of confirmed cases. Contact CDC Emergency Operations: 770-488-7100 for emergency deployment.",
            },
        ],
        "post_exposure": (
            "Immediate ring vaccination with Ervebo for all high-risk contacts of confirmed Zaire Ebolavirus cases. "
            "Contact CDC Emergency Operations Center (770-488-7100) for vaccine access and deployment coordination. "
            "Also consider Inmazeb or Ebanga treatment for high-risk exposures — contact CDC."
        ),
        "where_to_get": (
            "Ervebo is not routinely available at pharmacies or clinics. "
            "Contact CDC Emergency Operations Center (770-488-7100) for emergency access. "
            "In outbreak settings, vaccine is deployed through CDC and WHO ring vaccination protocols."
        ),
    },

    "current_situation": (
        "Ebola remains endemic in Central and West Africa with periodic outbreaks. "
        "DRC has experienced multiple outbreaks since 2018. "
        "A small DRC outbreak was reported in 2024 (67 cases). "
        "The US has had rare imported cases — most recently in 2014 (2 cases treated in Atlanta). "
        "No current US or California cases as of March 2026. "
        "Two FDA-approved treatments (Inmazeb, Ebanga) and one vaccine (Ervebo) are now available for Zaire Ebolavirus."
    ),
    "ca_situation": (
        "No Ebola cases in California as of March 2026. "
        "CDPH maintains Ebola preparedness protocols and has designated Ebola Assessment Hospitals. "
        "Any suspected case in California must trigger immediate notification of CDPH and CDC. "
        "California hospitals with international travelers should maintain Ebola screening protocols. "
        "Healthcare workers should take travel histories from all febrile patients with recent Africa travel."
    ),

    "cdc_link": "https://www.cdc.gov/ebola/hcp/index.html",
    "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Ebola.aspx",
    "ca_reporting_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Reportable-Disease-and-Conditions.aspx",

    "clinical_guidance": {
        "icd10": "A98.4",
        "report_within": "IMMEDIATELY to local HD + CDPH + CDC (770-488-7100)",
        "isolation": "IMMEDIATE single-patient isolation before any other action. Full Ebola PPE for all HCWs. Trained donning/doffing with buddy system. Do NOT place in standard ER without advance preparation.",
        "infection_control": [
            "IMMEDIATELY isolate in single room — before any other action",
            "Activate hospital Ebola response plan immediately",
            "Full Ebola PPE — trained personnel only with buddy system",
            "Double gloves, fluid-resistant gown + impermeable apron",
            "Full face shield + N95 respirator (or PAPR)",
            "Leg covers and boot covers (two layers)",
            "Trained observer for all PPE donning and doffing",
            "Do NOT perform aerosol-generating procedures without PAPR",
            "All waste treated as Category A infectious substance",
            "Do NOT send specimens to standard laboratory — coordinate with CDPH",
            "Contact CDC Emergency Operations: 770-488-7100 immediately",
            "Coordinate transfer to designated Ebola Treatment Center",
            "Body fluids remain infectious after death — full PPE required for post-mortem care",
        ],
        "pep": {
            "window": "Within 48–72 hours of high-risk exposure",
            "options": [
                {
                    "agent": "Ervebo (rVSV-ZEBOV) vaccine",
                    "population": "All high-risk contacts of confirmed Zaire Ebolavirus",
                    "dose": "Single dose 1 mL SC",
                    "timing": "Within 48–72 hours of exposure — ring vaccination",
                    "notes": "FDA approved for Zaire Ebolavirus. Contact CDC Emergency Operations for emergency deployment: 770-488-7100. Rapid protection within 10 days.",
                },
                {
                    "agent": "Inmazeb (Atoltivimab + maftivimab + odesivimab)",
                    "population": "Confirmed or suspected Zaire Ebolavirus — treatment and high-risk PEP",
                    "dose": "Single IV infusion (weight-based dosing) — contact CDC for protocol",
                    "timing": "As early as possible",
                    "notes": "FDA approved treatment — also consider for high-risk post-exposure. Contact CDC: 770-488-7100.",
                },
                {
                    "agent": "Symptom monitoring (lower-risk exposure)",
                    "population": "Brief contact without PPE breach, no direct fluid contact",
                    "dose": "Temperature monitoring twice daily × 21 days",
                    "timing": "Immediately after exposure assessment",
                    "notes": "Immediate isolation and notification of health authorities if any fever develops.",
                },
            ],
        },
        "treatment_clinical": [
            "IMMEDIATE: Isolate + call CDPH + call CDC Emergency Operations (770-488-7100)",
            "Activate hospital Ebola Treatment Center transfer protocol",
            "Inmazeb (atoltivimab/maftivimab/odesivimab) — FDA approved, Zaire Ebolavirus",
            "  Administer as single IV infusion — contact CDC for dosing protocol",
            "Ebanga (ansuvimab-zykl) — alternative FDA-approved monoclonal antibody",
            "Aggressive supportive care: IV fluid and electrolyte replacement",
            "  Correct hyponatremia, hypokalemia aggressively",
            "Vasopressors for septic shock",
            "Treat secondary bacterial infections with antibiotics",
            "Avoid invasive procedures where possible — hemorrhagic risk",
            "Do NOT use NSAIDs or aspirin — worsen bleeding",
            "Palliative care if multi-organ failure despite treatment",
        ],
        "checklist": [
            ("ISOLATE patient immediately", "First action — before anything else", "critical"),
            ("Call CDPH + CDC EmOps (770-488-7100)", "Immediately", "critical"),
            ("Apply full Ebola PPE with buddy system", "Before patient contact", "critical"),
            ("Activate hospital Ebola response plan", "Immediately", "critical"),
            ("Assess travel history (21-day window from Africa)", "Immediately", "critical"),
            ("Do NOT send specimens to standard lab", "Immediately", "critical"),
            ("Contact trace — all exposures since symptom onset", "Within 2 hours", "high"),
            ("Monitor all exposed HCWs × 21 days", "Starting immediately", "high"),
            ("Coordinate transfer to Ebola Treatment Center", "Within 24 hours", "high"),
            ("Brief all exposed HCWs on PPE protocols", "Immediately", "high"),
            ("Arrange Ervebo ring vaccination for contacts", "Via CDC — within 72 hours", "high"),
            ("Lab testing only through CDPH/CDC", "Before any specimen collection", "critical"),
        ],
    },
}