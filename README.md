# CaliPulse — California Public Health Intelligence Platform

A professional public health intelligence dashboard built with Python and Streamlit, grounded in CDPH and CDC data. Built by Dr. Priyanka Parikh (Epidemiologist, San Benito County Health & Human Services).

---

## Live Demo

[[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://calipulse.streamlit.app)](https://calipulse-c8kaqhwfeyp87ai6hky4tc.streamlit.app)

---

## Features

| Module | Description |
|--------|-------------|
| **Home** | Real-time Health Alert Feed — CDC HAN + CDPH advisories with severity classification |
| **Vaccine Hub** | 78 CDPH-aligned vaccines across 6 life stages — Babies through Seniors — with expandable clinical rationale and direct CDPH links |
| **Disease Library** | 16+ communicable diseases with clinical guidance tabs (Measles, TB, Hantavirus, Ebola) including infection control, PEP protocols, and investigation checklists |
| **Analytics** | County-level MMR/DTP coverage maps (ESRI basemap), CA vs national benchmarks, coverage trends 2014–2024, low-coverage gap analysis, flu surveillance |
| **Vaccine Safety** | FDA FAERS signal detection (ROR analysis), adverse event demographics, AI-powered safety analysis, and RAG-grounded Q&A |
| **School Compliance** | CDPH school immunization assessment with county maps, district aggregation, and AI coverage gap analysis |
| **AI Health Advisor** | LangChain agent grounded in CDPH/CDC guidelines — answers questions about vaccines, schedules, outbreaks, and providers |
| **Resources** | AI factsheet generator (English + Spanish), CDPH links, school entry requirements |

---

## Tech Stack

- **Frontend:** Streamlit
- **Maps:** Folium + ESRI World Street Map (Leaflet.js)
- **Charts:** Plotly
- **AI/LLM:** Groq (Llama 3.3 70B), LangChain
- **RAG:** ChromaDB + Groq
- **Data:** CDPH, CDC, FDA FAERS

---

## Data Sources

All data is sourced from official public health agencies:

| Dataset | Source | Notes |
|---------|--------|-------|
| County MMR/DTP coverage | CDPH School Immunization Assessment 2023–24 | County-level averages embedded |
| CA vs national benchmarks | CDC NIS-Child 2023 | Childhood vaccine coverage |
| MMR trend 2014–2024 | CDPH Annual School Assessments | Published annually |
| Flu surveillance | CDPH Sentinel Clinical Laboratories 2024–25 | Weekly positivity |
| Flu vaccination coverage | CDC NIS-Flu 2023–24 | Regional breakdown |
| Health Alert Feed | CDC Health Alert Network (HAN) + CDPH Advisories | 7 verified alerts through March 2026 |
| FDA FAERS | FDA FAERS quarterly data 2019–2024 | Embedded representative data; live OpenFDA API architecture included |
| Vaccine schedules | CDPH Immunization pages (Babies/Children/Preteens/Pregnancy/Adults) | 78 vaccines, direct CDPH links |
| School data | CDPH School Immunization Assessment 2023–24 | Representative sample; live CDPH fetch attempted first |
| Disease library | CDC, CDPH, WHO | Clinical guidance grounded in published protocols |

### Data Transparency Notes

- **County coverage maps:** County-level MMR values are sourced from CDPH published assessment data. The displayed county mean (equal-weighted across all 58 counties) differs from the CDPH statewide kindergartener average (~93%) because it weights all counties equally including low-enrollment rural counties.
- **School data:** Uses CDPH-format representative sample with county-level averages as seeds. Live CDPH xlsx fetch is wired but falls back gracefully.
- **FAERS data:** Embedded 2019–2024 aggregate data sourced from FDA FAERS quarterly files. ROR values are consistent with published pharmacovigilance literature. Live OpenFDA API architecture is present; sandbox blocks outbound API calls.
- **Health alerts:** Data represents CDC HAN and CDPH advisories verified through March 12, 2026. Numbers reflect the most recently published figures at that date.

---

## Setup

### Prerequisites
- Python 3.10+
- A [Groq API key](https://console.groq.com/) (free tier available)

### Installation

```bash
git clone https://github.com/yourusername/calipulse.git
cd calipulse
pip install -r requirements.txt
```

### Environment

Create a `.env` file in the project root:

```
GROQ_API_KEY=your_groq_api_key_here
```

### Run

```bash
streamlit run app.py
```

---

## Requirements

```
streamlit>=1.32.0
plotly>=5.18.0
pandas>=2.0.0
folium>=0.16.0
streamlit-folium>=0.18.0
python-dotenv>=1.0.0
groq>=0.7.0
langchain>=0.1.0
langchain-groq>=0.1.0
chromadb>=0.4.0
requests>=2.31.0
numpy>=1.24.0
```

---

## Project Structure

```
calipulse/
├── app.py                    # Main application — all page logic
├── pages_extra.py            # Vaccine Safety, School Compliance page renderers
├── data/
│   ├── analytics_data.py     # County coverage, state comparison, flu data
│   ├── diseases.py           # Disease library — 16+ diseases
│   ├── diseases_additions.py # Clinical guidance + Hantavirus + Ebola entries
│   ├── diseases_patch.py     # Patches diseases.py at import
│   ├── faers_data.py         # FDA FAERS vaccine safety data
│   ├── map_builder.py        # Folium ESRI map builder (shared)
│   ├── outbreak_rag.py       # Health Alert Feed + ChromaDB RAG
│   ├── risk_score.py         # Active outbreak county data
│   ├── school_data.py        # CDPH school immunization data
│   ├── vaccine_hub_data.py   # 78 vaccines from CDPH immunization pages
│   └── vax_agent.py          # LangChain AI Health Advisor agent
├── chroma_db/                # ChromaDB persistent vector store
└── .env                      # API keys (not committed)
```

---

## Clinical Guidance

The Disease Library includes structured clinical decision support for high-priority outbreak diseases:

- **Measles** — Airborne isolation, MMR/IG PEP protocols, Vitamin A dosing, investigation checklist
- **Tuberculosis** — DOT requirements, 3HP/INH/Rifampin LTBI regimens, RIPE treatment protocol
- **Hantavirus** — ECMO indications, fluid management, Sin Nombre vs Andes virus distinction
- **Ebola** — Full Ebola PPE protocol, Inmazeb/Ebanga treatment, Ervebo ring vaccination, emergency contacts

All clinical guidance is sourced from CDC, CDPH, and WHO published protocols. This tool is a reference resource — not a substitute for clinical judgment or local health department guidance.

---

## About

Built by **Dr. Priyanka Parikh**, MBBS, MPH  
Epidemiologist / Medical Epidemiologist  
San Benito County Health & Human Services

This platform extends her applied public health data science work including R Shiny surveillance dashboards, the VaxGuide AI Python/Streamlit application, and outbreak monitoring tools deployed for San Benito County.

---

## Disclaimer

This platform is for educational and public health reference purposes. Data reflects published CDC and CDPH surveillance reports through March 2026. Clinical guidance tabs are reference tools — always consult your local health department for reportable communicable diseases and an infectious disease specialist for clinical management decisions.
