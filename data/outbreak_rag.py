"""
CaliPulse — Outbreak Alert Feed + FAERS RAG Q&A
Two modules:
1. outbreak_alerts.py — CDC HAN scraper with embedded fallback alerts
2. faers_rag.py — ChromaDB vector store + Groq RAG for FAERS Q&A
"""

# ─────────────────────────────────────────────────────────────────────────────
#  MODULE 1: OUTBREAK ALERT FEED
#  Live source: CDC Health Alert Network (HAN) RSS
#  Fallback: embedded recent alerts (verified from CDC HAN, March 2026)
# ─────────────────────────────────────────────────────────────────────────────

import requests
import json
from datetime import datetime
import xml.etree.ElementTree as ET

CDC_HAN_RSS = "https://emergency.cdc.gov/han/feed.asp"
CDPH_ALERTS_RSS = "https://www.cdph.ca.gov/Programs/OPA/Pages/News.aspx"

# Embedded fallback — verified CDC/CDPH alerts March 2026
FALLBACK_ALERTS = [
    {
        "id": "han_00519",
        "source": "CDC HAN",
        "level": "CRITICAL",
        "level_color": "#C0152A",
        "disease": "Measles",
        "title": "Measles Outbreak — 1,362 Cases in 31 States",
        "summary": "CDC reports the largest US measles outbreak in 30 years. "
                   "South Carolina remains the epicenter with 997+ cases. "
                   "3 deaths reported nationally. 94% of cases were unvaccinated. "
                   "Healthcare providers should ensure all patients are up to date "
                   "with MMR vaccination.",
        "action": "Verify MMR vaccination status for all patients. "
                  "Report suspected cases immediately. "
                  "Administer MMR or IG within 72 hours of exposure.",
        "date": "2026-03-12",
        "url": "https://emergency.cdc.gov/han/2026/han00519.asp",
        "ca_cases": 29,
        "tags": ["measles", "outbreak", "vaccine-preventable"],
    },
    {
        "id": "han_00518",
        "source": "CDC HAN",
        "level": "ELEVATED",
        "level_color": "#B45309",
        "disease": "Influenza",
        "title": "Severe Influenza Season 2024-25 — Third Most Severe Since 2010",
        "summary": "The 2024-25 influenza season is tracking as the third most severe "
                   "since 2010. 26 million illnesses, 340,000 hospitalizations, and "
                   "101 pediatric deaths reported nationally. California positivity "
                   "remains at 14.1% as of March 2026 — still above epidemic threshold.",
        "action": "Vaccinate all patients who have not received the current season flu vaccine. "
                  "Consider antiviral treatment (oseltamivir) for high-risk patients. "
                  "Implement respiratory precautions in healthcare settings.",
        "date": "2026-03-09",
        "url": "https://emergency.cdc.gov/han/2026/han00518.asp",
        "ca_cases": None,
        "tags": ["influenza", "respiratory", "seasonal"],
    },
    {
        "id": "cdph_2026_03",
        "source": "CDPH",
        "level": "ELEVATED",
        "level_color": "#B45309",
        "disease": "Pertussis",
        "title": "Pertussis Cases Up 500% vs 2023 — Infant Risk Elevated",
        "summary": "California reported 1,915 pertussis cases January–September 2025, "
                   "with infant cases under 4 months up 54% compared to 2024. "
                   "National cases in 2024 reached 35,435 — the highest since 2014. "
                   "Pregnant women and close contacts of infants are priority groups.",
        "action": "Administer Tdap to all pregnant patients at 27–36 weeks gestation. "
                  "Ensure all household contacts of newborns are vaccinated (cocooning). "
                  "Report suspected cases to local health department within 1 business day.",
        "date": "2026-02-28",
        "url": "https://www.cdph.ca.gov/Programs/CID/DCDC/pages/immunization/pertussis.aspx",
        "ca_cases": 1915,
        "tags": ["pertussis", "whooping cough", "infant", "pregnancy"],
    },
    {
        "id": "cdph_2026_02",
        "source": "CDPH",
        "level": "ADVISORY",
        "level_color": "#0066CC",
        "disease": "RSV",
        "title": "Nirsevimab Eligibility Extended Through April 30, 2026",
        "summary": "CDPH has extended nirsevimab (Beyfortus) eligibility for infants "
                   "through April 30, 2026. CA RSV test positivity remains at 3.1% "
                   "as of March 2026. Both Beyfortus and Clesrovimab (Enflonsia) "
                   "are available for eligible infants entering their first RSV season.",
        "action": "Administer nirsevimab to all eligible infants before April 30, 2026. "
                  "Counsel parents of infants born after October 2025. "
                  "Pregnant patients at 32–36 weeks may receive Abrysvo maternal vaccine.",
        "date": "2026-03-01",
        "url": "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/rsv.aspx",
        "ca_cases": None,
        "tags": ["RSV", "infant", "nirsevimab", "respiratory"],
    },
    {
        "id": "han_00516",
        "source": "CDC HAN",
        "level": "ADVISORY",
        "level_color": "#0066CC",
        "disease": "Mpox",
        "title": "Clade Ib Mpox — Continued International Spread",
        "summary": "Clade Ib mpox continues to spread in central and eastern Africa "
                   "with limited international importations. CDC advises heightened "
                   "clinical awareness for travelers returning from affected regions. "
                   "JYNNEOS vaccination remains recommended for high-risk individuals.",
        "action": "Assess travel history for patients presenting with rash illness. "
                  "Offer JYNNEOS to eligible high-risk patients. "
                  "Report suspected cases immediately to local health department.",
        "date": "2026-02-14",
        "url": "https://emergency.cdc.gov/han/2026/han00516.asp",
        "ca_cases": None,
        "tags": ["mpox", "monkeypox", "travel", "international"],
    },
    {
        "id": "cdph_2026_01",
        "source": "CDPH",
        "level": "ADVISORY",
        "level_color": "#0066CC",
        "disease": "TB",
        "title": "TB Cases Increasing in California — Targeted Testing Recommended",
        "summary": "California reported 1,923 TB cases in 2024, continuing an upward "
                   "trend since 2022. CA accounts for approximately 22% of all US TB "
                   "cases. Foreign-born individuals, people experiencing homelessness, "
                   "and agricultural workers remain highest-risk groups.",
        "action": "Screen all high-risk patients using IGRA or TST. "
                  "Initiate LTBI treatment for positive tests when indicated. "
                  "Ensure proper respiratory isolation for suspected active TB. "
                  "Report all TB cases to local health department within 1 business day.",
        "date": "2026-01-20",
        "url": "https://www.cdph.ca.gov/Programs/CID/DCDC/pages/tuberculosis.aspx",
        "ca_cases": 1923,
        "tags": ["tuberculosis", "TB", "LTBI", "respiratory"],
    },
    {
        "id": "han_00514",
        "source": "CDC HAN",
        "level": "ADVISORY",
        "level_color": "#0066CC",
        "disease": "Norovirus",
        "title": "Elevated Norovirus Activity — Institutional Outbreaks Reported",
        "summary": "CDC reports above-average norovirus activity with multiple "
                   "institutional outbreaks in long-term care facilities, cruise ships, "
                   "and schools. GII.17 is the predominant genotype this season. "
                   "Standard infection control measures remain the primary prevention strategy.",
        "action": "Implement contact and droplet precautions during outbreaks. "
                  "Exclude symptomatic food handlers for at least 48 hours after recovery. "
                  "Enforce strict hand hygiene — alcohol-based sanitizers are less effective; "
                  "soap and water preferred.",
        "date": "2026-01-08",
        "url": "https://emergency.cdc.gov/han/2026/han00514.asp",
        "ca_cases": None,
        "tags": ["norovirus", "gastroenteritis", "institutional", "foodborne"],
    },
]


def fetch_live_alerts():
    """
    Attempt to fetch CDC HAN RSS feed.
    Returns list of parsed alerts or None if unavailable.
    """
    try:
        r = requests.get(CDC_HAN_RSS, timeout=6,
                         headers={"User-Agent": "Mozilla/5.0"})
        if r.status_code == 200:
            root = ET.fromstring(r.content)
            items = root.findall(".//item")
            alerts = []
            for item in items[:10]:
                title = item.findtext("title", "")
                link  = item.findtext("link", "")
                desc  = item.findtext("description", "")
                date  = item.findtext("pubDate", "")
                alerts.append({
                    "id": link.split("/")[-1],
                    "source": "CDC HAN",
                    "level": "ADVISORY",
                    "level_color": "#0066CC",
                    "disease": title.split("—")[0].strip() if "—" in title else "General",
                    "title": title,
                    "summary": desc[:300] if desc else "",
                    "action": "See full CDC HAN alert for clinical guidance.",
                    "date": date[:10] if date else "",
                    "url": link,
                    "ca_cases": None,
                    "tags": [],
                })
            return alerts if alerts else None
    except Exception:
        pass
    return None


def get_alerts(use_live=False):
    """Return alerts list — live if available, fallback otherwise."""
    if use_live:
        live = fetch_live_alerts()
        if live:
            return live, True
    return FALLBACK_ALERTS, False


def get_alert_by_disease(disease_name):
    """Return alerts matching a disease name."""
    dl = disease_name.lower()
    return [a for a in FALLBACK_ALERTS
            if dl in a["disease"].lower()
            or any(dl in t for t in a.get("tags", []))]


# ─────────────────────────────────────────────────────────────────────────────
#  MODULE 2: FAERS RAG Q&A
#  ChromaDB vector store built from FAERS data summaries
#  Groq LLM answers grounded in the vector store context
# ─────────────────────────────────────────────────────────────────────────────

def build_faers_documents():
    """
    Build document corpus from FAERS embedded data.
    Each document is a detailed narrative about one vaccine's safety profile.
    """
    from data.faers_data import (
        VACCINES, FAERS_TOP_REACTIONS, FAERS_SUMMARY,
        FAERS_ROR, FAERS_AGE_GROUPS, FAERS_SEX
    )

    documents = []
    ids = []
    metadatas = []

    for vaccine_name in VACCINES:
        summary = FAERS_SUMMARY.get(vaccine_name, {})
        reactions = FAERS_TOP_REACTIONS.get(vaccine_name, [])
        ror_data  = FAERS_ROR.get(vaccine_name, [])
        age_data  = FAERS_AGE_GROUPS.get(vaccine_name, {})
        sex_data  = FAERS_SEX.get(vaccine_name, {})

        # Top reactions narrative
        top_rxn_text = ", ".join(
            f"{r['reaction']} ({r['count']:,} reports, {r['serious_pct']:.0f}% serious)"
            for r in reactions[:8])

        # Signals narrative
        signals = [r for r in ror_data if r.get("signal")]
        signal_text = (
            ", ".join(f"{s['reaction']} (ROR={s['ror']:.1f})" for s in signals)
            if signals else "No signals above ROR threshold of 2.0"
        )

        # Age narrative
        if age_data.get("groups"):
            dominant_age = age_data["groups"][
                age_data["pct"].index(max(age_data["pct"]))]
            age_text = (f"Most reports in {dominant_age} age group "
                       f"({max(age_data['pct']):.0f}% of reports)")
        else:
            age_text = "Age distribution not available"

        # Sex narrative
        female_pct = sex_data.get("Female", 0)
        sex_text = f"{female_pct:.0f}% female, {sex_data.get('Male',0):.0f}% male"

        doc = (
            f"VACCINE: {vaccine_name}\n"
            f"Category: {VACCINES[vaccine_name]['category']}\n"
            f"Description: {VACCINES[vaccine_name]['description']}\n\n"
            f"FAERS OVERVIEW ({summary.get('years','2019-2024')}):\n"
            f"Total adverse event reports: {summary.get('total_reports',0):,}\n"
            f"Serious event rate: {summary.get('serious_pct',0):.1f}%\n"
            f"Death reports: {summary.get('death_reports',0):,}\n\n"
            f"TOP ADVERSE REACTIONS:\n{top_rxn_text}\n\n"
            f"SAFETY SIGNALS (ROR ≥ 2.0):\n{signal_text}\n\n"
            f"DEMOGRAPHICS:\n"
            f"Age distribution: {age_text}\n"
            f"Sex distribution: {sex_text}\n\n"
            f"CLINICAL CONTEXT:\n"
            f"FAERS reports are voluntary and do not establish causation. "
            f"High report counts reflect vaccine utilization, not necessarily risk. "
            f"Signals identified through Reporting Odds Ratio (ROR) analysis "
            f"require further epidemiological investigation to establish causality."
        )

        documents.append(doc)
        ids.append(f"faers_{vaccine_name.lower().replace(' ','_').replace('(','').replace(')','').replace('/','_')}")
        metadatas.append({
            "vaccine": vaccine_name,
            "total_reports": summary.get("total_reports", 0),
            "serious_pct": summary.get("serious_pct", 0),
            "signal_count": len(signals),
        })

    return documents, ids, metadatas


def get_or_create_faers_collection():
    """
    Get or create ChromaDB collection for FAERS data.
    Uses in-memory client to avoid file permission issues.
    """
    import chromadb
    from chromadb.utils import embedding_functions

    # Use persistent client if possible, fall back to in-memory
    try:
        import os
        db_path = os.path.join(os.path.dirname(os.path.dirname(__file__)),
                               "chroma_db", "faers")
        client = chromadb.PersistentClient(path=db_path)
    except Exception:
        client = chromadb.Client()

    # Check if collection exists with data
    try:
        collection = client.get_collection("faers_safety")
        if collection.count() > 0:
            return collection
    except Exception:
        pass

    # Build and populate collection
    collection = client.get_or_create_collection(
        name="faers_safety",
        metadata={"hnsw:space": "cosine"})

    docs, ids, metas = build_faers_documents()

    # Add in batches
    collection.upsert(documents=docs, ids=ids, metadatas=metas)
    return collection


def faers_rag_query(question, collection, groq_api_key, n_results=3):
    """
    RAG pipeline: retrieve relevant FAERS documents then answer with Groq.
    Returns answer string and list of retrieved vaccine names for citation.
    """
    from groq import Groq

    # Retrieve relevant documents
    results = collection.query(
        query_texts=[question],
        n_results=min(n_results, collection.count()))

    if not results["documents"] or not results["documents"][0]:
        return "No relevant FAERS data found for this question.", []

    context_docs = results["documents"][0]
    retrieved_vaccines = [
        m.get("vaccine", "Unknown")
        for m in results["metadatas"][0]
    ]

    context = "\n\n---\n\n".join(context_docs)

    client = Groq(api_key=groq_api_key)

    system_prompt = (
        "You are a pharmacovigilance analyst with expertise in FDA FAERS data. "
        "Answer questions using ONLY the FAERS data provided in the context below. "
        "Be precise, cite specific numbers when available, and always note that "
        "FAERS reports are voluntary and do not establish causation. "
        "If the context does not contain enough information to answer, say so clearly. "
        "Keep answers concise — 3-5 sentences unless the question requires more detail."
    )

    user_prompt = (
        f"FAERS DATA CONTEXT:\n\n{context}\n\n"
        f"QUESTION: {question}\n\n"
        f"Answer based only on the FAERS data provided above."
    )

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user",   "content": user_prompt},
        ],
        max_tokens=400,
        temperature=0.05)

    answer = response.choices[0].message.content
    return answer, retrieved_vaccines