# data/vaccines.py
# =========================================
# ALL vaccine data lives here
# app.py imports from this file
# =========================================

# ── CHILDHOOD VACCINES ───────────────────
CHILDHOOD_VACCINES = [
    {
        "name": "Hepatitis B (HepB)",
        "short": "HepB",
        "age_first_given": "Birth",
        "diseases": ["Hepatitis B", "Liver cancer", "Chronic liver disease"],
        "effectiveness": 95,
        "doses": "3 doses",
        "schedule": "Birth, 1-2 months, 6-18 months",
        "color": "#FF7F0E",
        "description": "Hepatitis B vaccine protects against hepatitis B virus — a leading cause of chronic liver disease and liver cancer worldwide. First dose given at birth before leaving hospital.",
        "who_needs": "All newborns. Unvaccinated children and adults.",
        "side_effects": "Soreness at injection site, mild fever. Serious reactions are rare.",
        "should_not_get": "Anyone with severe allergic reaction to a previous HepB dose.",
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/hepatitis-b.aspx"
    },
    {
        "name": "DTaP",
        "short": "DTaP",
        "age_first_given": "2 months",
        "diseases": ["Diphtheria", "Tetanus", "Pertussis (Whooping Cough)"],
        "effectiveness": 97,
        "doses": "5 doses",
        "schedule": "2, 4, 6, 15-18 months, 4-6 years",
        "color": "#2CA02C",
        "description": "DTaP protects against three serious diseases. Pertussis (whooping cough) is especially dangerous for infants under 1 year — causes violent coughing fits and can be fatal.",
        "who_needs": "All children. Booster (Tdap) for preteens, adults, and pregnant people.",
        "side_effects": "Soreness, redness at injection site. Mild fever. Fussiness in babies.",
        "should_not_get": "Children who had a severe reaction to a previous DTaP dose.",
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/pertussis.aspx"
    },
    {
        "name": "Hib (Haemophilus influenzae type b)",
        "short": "Hib",
        "age_first_given": "2 months",
        "diseases": ["Bacterial meningitis", "Pneumonia", "Epiglottitis"],
        "effectiveness": 95,
        "doses": "3-4 doses",
        "schedule": "2, 4, 6 months, 12-15 months booster",
        "color": "#8C564B",
        "description": "Hib vaccine prevents a type of bacteria that was once the leading cause of bacterial meningitis in children under 5. Before this vaccine, Hib caused 20,000 serious infections per year in the US.",
        "who_needs": "All children under 5. Not routinely given to older children or adults.",
        "side_effects": "Redness and warmth at injection site. Low fever.",
        "should_not_get": "Infants under 6 weeks old.",
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/Hib.aspx"
    },
    {
        "name": "PCV15/PCV20 (Pneumococcal)",
        "short": "PCV",
        "age_first_given": "2 months",
        "diseases": ["Pneumococcal pneumonia", "Meningitis", "Blood infections"],
        "effectiveness": 90,
        "doses": "4 doses",
        "schedule": "2, 4, 6 months, 12-15 months",
        "color": "#E377C2",
        "description": "Pneumococcal conjugate vaccine prevents infections caused by Streptococcus pneumoniae bacteria — the most common cause of bacterial meningitis in children and adults.",
        "who_needs": "All children. Adults 65+ and those with certain conditions.",
        "side_effects": "Soreness, redness at injection site. Low fever. Fussiness.",
        "should_not_get": "Severe allergy to any component of the vaccine.",
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/pneumococcal.aspx"
    },
    {
        "name": "Rotavirus (RV)",
        "short": "RV",
        "age_first_given": "2 months",
        "diseases": ["Rotavirus gastroenteritis", "Severe diarrhea", "Dehydration"],
        "effectiveness": 85,
        "doses": "2-3 doses (oral)",
        "schedule": "2, 4 months (and 6 months for some brands)",
        "color": "#BCBD22",
        "description": "Rotavirus vaccine is given by mouth — not a shot. Before this vaccine, rotavirus caused 400,000 doctor visits and 55,000-70,000 hospitalizations in US children annually.",
        "who_needs": "All infants. Must start by 15 weeks old — cannot start later.",
        "side_effects": "Mild, temporary diarrhea or vomiting. Given orally.",
        "should_not_get": "Infants with history of intussusception. Severe combined immunodeficiency.",
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/rotavirus.aspx"
    },
    {
        "name": "IPV (Polio)",
        "short": "IPV",
        "age_first_given": "2 months",
        "diseases": ["Polio", "Paralysis"],
        "effectiveness": 99,
        "doses": "4 doses",
        "schedule": "2, 4 months, 6-18 months, 4-6 years",
        "color": "#17BECF",
        "description": "Inactivated Polio Vaccine has nearly eradicated polio worldwide. Polio can cause permanent paralysis within hours. IPV is extremely safe — contains no live virus.",
        "who_needs": "All children. Unvaccinated adults at risk.",
        "side_effects": "Slight soreness at injection site. Very safe.",
        "should_not_get": "Severe allergy to neomycin, streptomycin, or polymyxin B.",
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/polio.aspx"
    },
    {
        "name": "Influenza (Flu)",
        "short": "Flu",
        "age_first_given": "6 months",
        "diseases": ["Influenza"],
        "effectiveness": 60,
        "doses": "Annual",
        "schedule": "Every year. Two doses first season for children under 9.",
        "color": "#FFD700",
        "description": "Annual flu vaccine is updated every year to match circulating strains. Cannot give you the flu. Significantly reduces hospitalization especially in high-risk groups.",
        "who_needs": "Everyone 6 months and older every year.",
        "side_effects": "Soreness at injection site. Mild fever. Cannot give you the flu.",
        "should_not_get": "Infants under 6 months. Discuss with provider if severe egg allergy.",
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/Influenza.aspx"
    },
    {
        "name": "COVID-19",
        "short": "COVID",
        "age_first_given": "6 months",
        "diseases": ["COVID-19", "Long COVID", "Severe illness"],
        "effectiveness": 75,
        "doses": "Updated annually",
        "schedule": "Updated 2025-2026 formula. Annual or as recommended.",
        "color": "#AEC7E8",
        "description": "Updated COVID-19 vaccines protect against current circulating variants. CDPH strongly recommends for all ages 6 months and older.",
        "who_needs": "Everyone 6 months and older.",
        "side_effects": "Soreness, redness at injection site. Fatigue, mild fever 1-2 days.",
        "should_not_get": "Severe allergy to any vaccine component. Discuss timing with provider if currently ill.",
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/COVID-19/vaccines.aspx"
    },
    {
        "name": "MMR",
        "short": "MMR",
        "age_first_given": "12 months",
        "diseases": ["Measles", "Mumps", "Rubella"],
        "effectiveness": 97,
        "doses": "2 doses",
        "schedule": "12-15 months, 4-6 years",
        "color": "#D62728",
        "description": "One of the most effective vaccines ever created. Two doses provide 97% protection against measles. Currently seeing outbreaks nationally — one unvaccinated person with measles can infect 9 others.",
        "who_needs": "All children. Adults born after 1957 who lack evidence of immunity.",
        "side_effects": "Mild rash, fever, temporary joint pain. Much milder than the actual diseases.",
        "should_not_get": "Pregnant people. Severe immunodeficiency. Allergy to neomycin or gelatin.",
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/measles.aspx"
    },
    {
        "name": "Varicella (Chickenpox)",
        "short": "VAR",
        "age_first_given": "12 months",
        "diseases": ["Chickenpox", "Shingles (later in life)"],
        "effectiveness": 92,
        "doses": "2 doses",
        "schedule": "12-15 months, 4-6 years",
        "color": "#9467BD",
        "description": "Prevents chickenpox and reduces risk of shingles later in life. Before vaccine, nearly every person got chickenpox — 4 million cases per year in the US.",
        "who_needs": "All children who have not had chickenpox. Susceptible adults.",
        "side_effects": "Soreness at injection site. Mild rash in some people.",
        "should_not_get": "Pregnant people. Immunocompromised individuals. Allergy to gelatin or neomycin.",
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/varicella.aspx"
    },
    {
        "name": "Hepatitis A (HepA)",
        "short": "HepA",
        "age_first_given": "12 months",
        "diseases": ["Hepatitis A", "Liver inflammation"],
        "effectiveness": 94,
        "doses": "2 doses",
        "schedule": "12-23 months, 6 months later",
        "color": "#F7B6D2",
        "description": "Hepatitis A spreads through contaminated food and water. Causes liver inflammation, jaundice, and can require hospitalization. Particularly important for travelers.",
        "who_needs": "All children 12-23 months. Unvaccinated older children and adults.",
        "side_effects": "Soreness at injection site. Headache. Fatigue.",
        "should_not_get": "Severe allergy to any vaccine component.",
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/hepatitis-a.aspx"
    },
    {
        "name": "Tdap",
        "short": "Tdap",
        "age_first_given": "11 years",
        "diseases": ["Tetanus", "Diphtheria", "Pertussis"],
        "effectiveness": 97,
        "doses": "1 dose then Td every 10 years",
        "schedule": "11-12 years. Td booster every 10 years after.",
        "color": "#98DF8A",
        "description": "Booster that extends protection from childhood DTaP. Pertussis immunity wanes — this restores it. Critical for anyone who will be around newborns. Recommended in every pregnancy.",
        "who_needs": "All preteens 11-12. Adults who never got Tdap. Every pregnancy.",
        "side_effects": "Soreness at injection site. Mild fever.",
        "should_not_get": "History of encephalopathy within 7 days of previous pertussis vaccine.",
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/pertussis.aspx"
    },
    {
        "name": "HPV (Human Papillomavirus)",
        "short": "HPV",
        "age_first_given": "11 years",
        "diseases": ["Cervical cancer", "Throat cancer", "Anal cancer", "Genital warts"],
        "effectiveness": 97,
        "doses": "2 doses (3 if started after age 15)",
        "schedule": "11-12 years recommended. Up to age 26 for all.",
        "color": "#FF9896",
        "description": "HPV vaccine prevents cancers caused by human papillomavirus. Prevents 6 types of cancer. Most effective when given before exposure.",
        "who_needs": "All preteens 11-12. Recommended through age 26 for all genders.",
        "side_effects": "Soreness, redness at injection site. Dizziness — sit for 15 min after.",
        "should_not_get": "Severe allergy to yeast or any vaccine component. Pregnant people — defer until after.",
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/hpv.aspx"
    },
    {
        "name": "MenACWY (Meningococcal)",
        "short": "MenACWY",
        "age_first_given": "11 years",
        "diseases": ["Bacterial meningitis", "Meningococcal septicemia"],
        "effectiveness": 85,
        "doses": "2 doses",
        "schedule": "11-12 years, booster at 16 years",
        "color": "#C5B0D5",
        "description": "Prevents bacterial meningitis — a life-threatening infection of the brain and spinal cord lining. Can kill within 24 hours. Teens and college students at increased risk.",
        "who_needs": "All preteens 11-12. Booster at 16. College freshmen in dorms.",
        "side_effects": "Soreness at injection site. Mild fever.",
        "should_not_get": "Severe allergy to any vaccine component.",
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/meningococcal.aspx"
    },
    {
        "name": "MenB (Meningococcal B)",
        "short": "MenB",
        "age_first_given": "16 years",
        "diseases": ["Meningococcal B disease", "Bacterial meningitis"],
        "effectiveness": 80,
        "doses": "2-3 doses",
        "schedule": "16-23 years preferred. Based on shared decision.",
        "color": "#DBDB8D",
        "description": "Protects against serogroup B meningococcal disease — not covered by MenACWY. College students and teens are at higher risk. Some college campuses require this vaccine.",
        "who_needs": "Teens 16-23. High-risk individuals. Check college requirements.",
        "side_effects": "Soreness, redness at injection site. Fatigue. Mild fever.",
        "should_not_get": "Severe allergy to any vaccine component.",
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/meningococcal.aspx"
    },
    {
        "name": "RSV (Nirsevimab)",
        "short": "RSV",
        "age_first_given": "Birth",
        "diseases": ["RSV", "Respiratory syncytial virus"],
        "effectiveness": 80,
        "doses": "1 dose monoclonal antibody",
        "schedule": "Infants born during RSV season. Extended through April 2026 per CDPH.",
        "color": "#C49C94",
        "description": "RSV monoclonal antibody protects infants from severe RSV. CDPH extended recommendation through April 2026. RSV is the leading cause of infant hospitalization.",
        "who_needs": "All infants born during RSV season. High-risk infants up to 24 months.",
        "side_effects": "Injection site reactions. Very well tolerated.",
        "should_not_get": "Severe allergy to any component.",
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/rsv.aspx"
    },
]

# ── PREGNANCY VACCINES ───────────────────
PREGNANCY_VACCINES = {
    "Before Pregnancy": [
        {
            "name": "MMR",
            "diseases": ["Measles", "Mumps", "Rubella"],
            "why_important": "Rubella during pregnancy causes serious birth defects. Get MMR before pregnancy — cannot be given during pregnancy.",
            "timing": "At least 1 month before getting pregnant",
            "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/measles.aspx"
        },
        {
            "name": "Varicella",
            "diseases": ["Chickenpox"],
            "why_important": "Chickenpox during pregnancy can cause severe complications for mother and baby. Confirm immunity before pregnancy.",
            "timing": "At least 1 month before getting pregnant",
            "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/varicella.aspx"
        },
        {
            "name": "Hepatitis B",
            "diseases": ["Hepatitis B"],
            "why_important": "Hepatitis B can be passed to baby during birth. Ensure full series is complete before or during pregnancy.",
            "timing": "Before pregnancy if possible",
            "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/hepatitis-b.aspx"
        },
        {
            "name": "COVID-19",
            "diseases": ["COVID-19"],
            "why_important": "Pregnancy increases risk of severe COVID-19. Get up to date before pregnancy.",
            "timing": "Before pregnancy",
            "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/COVID-19/vaccines.aspx"
        },
    ],
    "During Pregnancy": [
        {
            "name": "Influenza",
            "diseases": ["Influenza"],
            "why_important": "Flu during pregnancy increases risk of preterm birth and hospitalization. Protects baby for first 6 months of life.",
            "timing": "Any trimester — get it as soon as available",
            "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/Influenza.aspx"
        },
        {
            "name": "Tdap",
            "diseases": ["Pertussis", "Tetanus", "Diphtheria"],
            "why_important": "Every pregnancy — even if vaccinated before. Passes antibodies to baby before birth. About 90% effective at preventing infant hospitalization.",
            "timing": "27-36 weeks of EVERY pregnancy",
            "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/pertussis.aspx"
        },
        {
            "name": "COVID-19",
            "diseases": ["COVID-19"],
            "why_important": "CDPH strongly recommends COVID-19 vaccine during pregnancy. Reduces risk of preterm birth, ICU admission, and death.",
            "timing": "Any trimester",
            "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/COVID-19/vaccines.aspx"
        },
        {
            "name": "RSV Maternal Vaccine",
            "diseases": ["RSV"],
            "why_important": "Passes RSV-protecting antibodies to baby before birth. Protects baby for first 6 months. Alternative to nirsevimab for baby after birth.",
            "timing": "32-36 weeks",
            "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/rsv.aspx"
        },
    ],
    "After Birth": [
        {
            "name": "MMR (if not immune)",
            "diseases": ["Measles", "Mumps", "Rubella"],
            "why_important": "If not immune — get MMR immediately after delivery before leaving hospital.",
            "timing": "Immediately postpartum",
            "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/measles.aspx"
        },
        {
            "name": "Influenza (annual)",
            "diseases": ["Influenza"],
            "why_important": "Protects you and your baby through breastfeeding antibodies.",
            "timing": "Every year",
            "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/Influenza.aspx"
        },
    ]
}

# ── ADULT VACCINES (19-64) ───────────────
ADULT_VACCINES = [
    {
        "name": "COVID-19",
        "diseases": ["COVID-19"],
        "who_needs": "Everyone 19+",
        "schedule": "Updated 2025-2026 formula annually",
        "effectiveness": 75,
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/COVID-19/vaccines.aspx"
    },
    {
        "name": "Influenza",
        "diseases": ["Influenza"],
        "who_needs": "Everyone 19+ annually",
        "schedule": "Every fall",
        "effectiveness": 60,
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/Influenza.aspx"
    },
    {
        "name": "Tdap / Td",
        "diseases": ["Tetanus", "Diphtheria", "Pertussis"],
        "who_needs": "All adults — Tdap once if never received, then Td every 10 years",
        "schedule": "Tdap once, Td booster every 10 years",
        "effectiveness": 97,
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/pertussis.aspx"
    },
    {
        "name": "HPV",
        "diseases": ["HPV-related cancers", "Genital warts"],
        "who_needs": "All adults through age 26. Ages 27-45 discuss with provider.",
        "schedule": "2-3 dose series",
        "effectiveness": 97,
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/hpv.aspx"
    },
    {
        "name": "Hepatitis B",
        "diseases": ["Hepatitis B"],
        "who_needs": "Unvaccinated adults. High-risk individuals.",
        "schedule": "3 dose series or 2 dose series (Heplisav-B)",
        "effectiveness": 95,
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/hepatitis-b.aspx"
    },
    {
        "name": "Hepatitis A",
        "diseases": ["Hepatitis A"],
        "who_needs": "Travelers, high-risk groups, unvaccinated adults",
        "schedule": "2 dose series",
        "effectiveness": 94,
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/hepatitis-a.aspx"
    },
    {
        "name": "MMR",
        "diseases": ["Measles", "Mumps", "Rubella"],
        "who_needs": "Adults born after 1957 without evidence of immunity",
        "schedule": "1-2 doses",
        "effectiveness": 97,
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/measles.aspx"
    },
    {
        "name": "Varicella",
        "diseases": ["Chickenpox"],
        "who_needs": "Adults with no evidence of immunity and no history of chickenpox",
        "schedule": "2 doses, 4-8 weeks apart",
        "effectiveness": 92,
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/varicella.aspx"
    },
]

# ── SENIOR VACCINES (65+) ────────────────
SENIOR_VACCINES = [
    {
        "name": "COVID-19",
        "diseases": ["COVID-19"],
        "who_needs": "All adults 65+",
        "schedule": "Updated formula. Adults 65+ may receive additional dose.",
        "effectiveness": 75,
        "note": "Adults 65+ may receive a second dose of updated vaccine 6 months after first",
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/COVID-19/vaccines.aspx"
    },
    {
        "name": "Influenza High-Dose",
        "diseases": ["Influenza"],
        "who_needs": "All adults 65+",
        "schedule": "Every fall — high-dose preferred for 65+",
        "effectiveness": 75,
        "note": "High-dose flu vaccine provides stronger immune response in older adults",
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/Influenza.aspx"
    },
    {
        "name": "Pneumococcal (PCV20 or PPSV23)",
        "diseases": ["Pneumococcal pneumonia", "Meningitis"],
        "who_needs": "All adults 65+",
        "schedule": "1 dose PCV20 (preferred) or PCV15 + PPSV23",
        "effectiveness": 88,
        "note": "Prevents the most common cause of bacterial pneumonia in older adults",
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/pneumococcal.aspx"
    },
    {
        "name": "RSV Vaccine",
        "diseases": ["RSV"],
        "who_needs": "Adults 60+ — shared decision with provider",
        "schedule": "1 dose",
        "effectiveness": 83,
        "note": "RSV can cause severe respiratory illness in older adults",
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/rsv.aspx"
    },
    {
        "name": "Shingles (Shingrix)",
        "diseases": ["Shingles", "Post-herpetic neuralgia"],
        "who_needs": "All adults 50+",
        "schedule": "2 doses, 2-6 months apart",
        "effectiveness": 97,
        "note": "1 in 3 people will get shingles in their lifetime. Shingrix is 97% effective.",
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/shingles.aspx"
    },
    {
        "name": "Td Booster",
        "diseases": ["Tetanus", "Diphtheria"],
        "who_needs": "All adults — every 10 years",
        "schedule": "Every 10 years",
        "effectiveness": 97,
        "note": "Tetanus immunity wanes — booster every 10 years maintains protection",
        "cdph_link": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/pertussis.aspx"
    },
]