# data/rag_engine.py
# =========================================
# M6 — RAG Pipeline using ChromaDB + Groq
# =========================================
# RAG = Retrieval-Augmented Generation
# Step 1: Load your disease/vaccine data into ChromaDB (vector database)
# Step 2: When user asks a question, find the most relevant chunks
# Step 3: Feed those chunks to Groq LLM as context
# Step 4: LLM answers using YOUR data — not hallucination
# =========================================

import os
import chromadb
from chromadb.utils import embedding_functions
from dotenv import load_dotenv
from pathlib import Path

# Load .env from vaxguide root folder
load_dotenv(dotenv_path=Path(__file__).parent.parent / ".env", override=True)
# ── ChromaDB setup ────────────────────────────────────────────────────────────
# Persistent storage — survives app restarts
# Like a SQLite database but for vector embeddings
CHROMA_PATH = os.path.join(os.path.dirname(__file__), "..", "chroma_db")


def get_chroma_client():
    return chromadb.PersistentClient(path=CHROMA_PATH)


def get_collection():
    client = get_chroma_client()
    # Use default embedding function (no API key needed)
    ef = embedding_functions.DefaultEmbeddingFunction()
    collection = client.get_or_create_collection(
        name="vaxguide_knowledge",
        embedding_function=ef,
        metadata={"hnsw:space": "cosine"}
    )
    return collection


# ── Load all data into ChromaDB ───────────────────────────────────────────────
def build_knowledge_base():
    """
    Load disease and vaccine data into ChromaDB.
    Only runs if collection is empty — safe to call every startup.
    Think of this as indexing your data for fast semantic search.
    """
    collection = get_collection()

    # Only seed if empty
    if collection.count() > 0:
        return collection.count()

    from data.diseases import DISEASES
    from data.vaccines import (
        CHILDHOOD_VACCINES, PREGNANCY_VACCINES,
        ADULT_VACCINES, SENIOR_VACCINES
    )

    documents = []
    metadatas = []
    ids = []

    # ── Index each disease ────────────────────────────────────────────────────
    for disease in DISEASES:
        did = disease["id"]

        # Overview chunk
        documents.append(
            f"Disease: {disease['name']} ({disease['scientific_name']})\n"
            f"Category: {disease['category']}\n"
            f"Severity: {disease['severity']}\n"
            f"Vaccine available: {'Yes' if disease['vaccine_available'] else 'No'}\n"
            f"Overview: {disease['overview']}\n"
            f"Transmission: {disease['transmission_detail']}\n"
            f"Routes: {'; '.join(disease['transmission_routes'])}"
        )
        metadatas.append({"type": "disease_overview", "disease": did, "name": disease["name"]})
        ids.append(f"{did}_overview")

        # Symptoms chunk
        symptoms_text = (
            "Common symptoms: " + "; ".join(disease["symptoms_common"]) +
            "\nSevere symptoms: " + "; ".join(disease["symptoms_severe"]) +
            f"\nWhen to seek care: {disease['when_to_seek_care']}"
        )
        documents.append(f"Disease: {disease['name']}\nSymptoms:\n{symptoms_text}")
        metadatas.append({"type": "symptoms", "disease": did, "name": disease["name"]})
        ids.append(f"{did}_symptoms")

        # Prevention & treatment chunk
        prev_text = (
            "Prevention: " + "; ".join(disease["prevention"]) +
            "\nTreatment: " + "; ".join(disease["treatment"]) +
            (f"\nClinical note: {disease['treatment_note']}" if disease.get("treatment_note") else "")
        )
        documents.append(f"Disease: {disease['name']}\nPrevention and Treatment:\n{prev_text}")
        metadatas.append({"type": "prevention_treatment", "disease": did, "name": disease["name"]})
        ids.append(f"{did}_prevention")

        # Current situation chunk
        documents.append(
            f"Disease: {disease['name']}\n"
            f"Current national situation: {disease['current_situation']}\n"
            f"California situation: {disease['ca_situation']}\n"
            f"Key stat: {disease['hero_stat']} — {disease['hero_context']}"
        )
        metadatas.append({"type": "current_situation", "disease": did, "name": disease["name"]})
        ids.append(f"{did}_situation")

        # Risk groups chunk
        documents.append(
            f"Disease: {disease['name']}\n"
            f"High risk groups: {'; '.join(disease['high_risk_groups'])}"
        )
        metadatas.append({"type": "risk_groups", "disease": did, "name": disease["name"]})
        ids.append(f"{did}_risk")

        # Immunization chunk if available
        if "immunization" in disease:
            imm = disease["immunization"]
            imm_text = f"Disease: {disease['name']}\nVaccination information:\n"
            if imm.get("why_important"):
                imm_text += f"Why important: {imm['why_important']}\n"
            if imm.get("schedules"):
                for s in imm["schedules"]:
                    imm_text += (
                        f"Group: {s['group']} | "
                        f"Doses: {s['doses']} | "
                        f"Schedule: {s['schedule']} | "
                        f"Effectiveness: {s['effectiveness']} | "
                        f"Notes: {s['notes']}\n"
                    )
            if imm.get("post_exposure"):
                imm_text += f"Post-exposure prophylaxis: {imm['post_exposure']}\n"
            if imm.get("where_to_get"):
                imm_text += f"Where to get vaccinated: {imm['where_to_get']}\n"
            documents.append(imm_text)
            metadatas.append({"type": "immunization", "disease": did, "name": disease["name"]})
            ids.append(f"{did}_immunization")

    # ── Index each vaccine ────────────────────────────────────────────────────
    all_vaccines = []
    for v in CHILDHOOD_VACCINES:
        all_vaccines.append(("childhood", v))
    for v in ADULT_VACCINES:
        all_vaccines.append(("adult", v))
    for v in SENIOR_VACCINES:
        all_vaccines.append(("senior", v))

    for stage, vaccines in PREGNANCY_VACCINES.items():
        for v in vaccines:
            all_vaccines.append(("pregnancy_" + stage.lower().replace(" ", "_"), v))

    for group, vax in all_vaccines:
        vname = vax["name"].lower().replace(" ", "_").replace("/", "_")[:30]
        vid = f"vax_{group}_{vname}"
        diseases_str = ", ".join(vax.get("diseases", []))
        text = (
            f"Vaccine: {vax['name']}\n"
            f"Group: {group}\n"
            f"Protects against: {diseases_str}\n"
            f"Schedule: {vax.get('schedule', '')}\n"
            f"Doses: {vax.get('doses', '')}\n"
            f"Effectiveness: {vax.get('effectiveness', '')}%\n"
        )
        if vax.get("age_first_given"):
            text += f"First given: {vax['age_first_given']}\n"
        if vax.get("who_needs"):
            text += f"Who needs it: {vax['who_needs']}\n"
        if vax.get("why_important"):
            text += f"Why important: {vax['why_important']}\n"
        if vax.get("timing"):
            text += f"Timing: {vax['timing']}\n"

        documents.append(text)
        metadatas.append({"type": "vaccine", "group": group, "name": vax["name"]})
        ids.append(vid[:60])

    # ── Add general CDPH/CDC guidance ────────────────────────────────────────
    general_docs = [
        (
            "VFC Program — Vaccines for Children\n"
            "The VFC program provides free vaccines to children who might not otherwise be vaccinated. "
            "Children qualify if they are: Medicaid/Medi-Cal eligible, uninsured, American Indian or Alaska Native, "
            "or underinsured (insurance doesn't cover vaccines). Children must be under 19 years old. "
            "VFC covers all ACIP-recommended vaccines including DTaP, MMR, Varicella, HepB, HepA, HPV, flu, COVID-19, and nirsevimab for RSV. "
            "To find VFC providers: call 1-877-243-8832 or visit eziz.cdph.ca.gov or myturn.ca.gov.",
            {"type": "general", "topic": "vfc_program"}
        ),
        (
            "California Immunization Requirements — School Entry\n"
            "California requires the following vaccines for school entry:\n"
            "Kindergarten (TK/K): HepB (3 doses), DTaP (5 doses), Polio/IPV (4 doses), MMR (2 doses), Varicella (2 doses).\n"
            "7th grade: Tdap booster (1 dose). Meningococcal not required but recommended.\n"
            "For exemptions: California only allows medical exemptions since 2020 (personal belief exemptions eliminated).\n"
            "Check immunization records: myvaccinerecord.cdph.ca.gov",
            {"type": "general", "topic": "school_requirements"}
        ),
        (
            "Pregnancy Vaccine Recommendations — CDPH\n"
            "Vaccines recommended during every pregnancy:\n"
            "1. Influenza (flu) — any trimester, get it as soon as available\n"
            "2. Tdap — 27-36 weeks of EVERY pregnancy (even if vaccinated before)\n"
            "3. COVID-19 — any trimester\n"
            "4. RSV (Abrysvo) — 32-36 weeks, September through January only\n"
            "Vaccines to get BEFORE pregnancy (not safe during): MMR, Varicella.\n"
            "All vaccines above pass antibodies to the baby before birth.",
            {"type": "general", "topic": "pregnancy_vaccines"}
        ),
        (
            "Travel Vaccine Recommendations — CDC\n"
            "Common travel vaccines:\n"
            "- Hepatitis A: recommended for travel to most countries\n"
            "- Hepatitis B: recommended for long stays or medical procedures abroad\n"
            "- Typhoid: South Asia, Southeast Asia, Africa, Latin America\n"
            "- Yellow Fever: required for entry to some African/South American countries\n"
            "- Meningococcal ACWY: required for Hajj/Umrah, recommended for Sub-Saharan Africa\n"
            "- Japanese Encephalitis: rural Asia, long stays\n"
            "- Malaria prophylaxis: Sub-Saharan Africa, South Asia (not a vaccine, medication)\n"
            "Book travel clinic appointment 4-6 weeks before departure.\n"
            "Find travel clinics: wwwnc.cdc.gov/travel/page/find-clinics",
            {"type": "general", "topic": "travel_vaccines"}
        ),
        (
            "Current Outbreak Alerts — March 2026\n"
            "MEASLES: 1,362 confirmed US cases in 2026 (through March 12). 31 states. "
            "South Carolina epicenter: 997+ cases. 3 deaths. 94% of cases unvaccinated. "
            "California: 29 confirmed cases, 3 outbreaks — Shasta, Sacramento/Placer, Riverside/LA/SB/Orange Counties. "
            "Action: Verify 2 MMR doses immediately. MMR post-exposure within 72 hours of exposure.\n"
            "PERTUSSIS: US 2024: 35,435 cases — highest since 2014. CA 2025: 1,915 cases (Jan-Sep). "
            "54% increase in infant cases under 4 months. Tdap in pregnancy is 90% effective. "
            "Action: Tdap at 27-36 weeks every pregnancy. DTaP on schedule for children.\n"
            "INFLUENZA: 2025-26 season 3rd most severe since 2010. 26 million US illnesses. "
            "101 pediatric deaths, 85% unvaccinated. Flu still circulating as of March 2026.\n"
            "RSV: CA activity elevated. Nirsevimab extended through April 30, 2026.",
            {"type": "general", "topic": "outbreak_alerts"}
        ),
        (
            "Adult Vaccine Catch-up — What Adults Need\n"
            "Many adults are missing vaccines. Key catch-up vaccines:\n"
            "- Flu: Every year for everyone 6 months and older\n"
            "- COVID-19: Annual updated formula\n"
            "- Tdap: Once if never received, then Td every 10 years\n"
            "- MMR: 1-2 doses if born after 1957 without documented immunity\n"
            "- Varicella: 2 doses if no history of chickenpox\n"
            "- HepB: 3 doses (or 2-dose Heplisav-B) if never vaccinated\n"
            "- HepA: 2 doses for travelers, high-risk groups\n"
            "- HPV: Through age 26 for all; ages 27-45 discuss with provider\n"
            "- Shingrix (Shingles): 2 doses for adults 50+\n"
            "- Pneumococcal (PCV20): 1 dose for adults 65+\n"
            "- RSV vaccine: Adults 75+, or 50-74 at increased risk",
            {"type": "general", "topic": "adult_catchup"}
        ),
    ]

    for text, metadata in general_docs:
        topic = metadata["topic"]
        documents.append(text)
        metadatas.append(metadata)
        ids.append(f"general_{topic}")

    # Add all documents to ChromaDB in one batch
    collection.add(documents=documents, metadatas=metadatas, ids=ids)
    return len(documents)


# ── Search the knowledge base ─────────────────────────────────────────────────
def search_knowledge(query, n_results=4, filter_type=None):
    """
    Semantic search — finds the most relevant chunks for a question.
    Like a smart CTRL+F that understands meaning, not just keywords.
    """
    collection = get_collection()
    if collection.count() == 0:
        build_knowledge_base()

    where = {"type": filter_type} if filter_type else None

    results = collection.query(
        query_texts=[query],
        n_results=min(n_results, collection.count()),
        where=where
    )

    # Return list of (text, metadata) tuples
    docs = results["documents"][0]
    metas = results["metadatas"][0]
    return list(zip(docs, metas))


# ── Ask the AI ────────────────────────────────────────────────────────────────
def ask_vaxguide(question, conversation_history=None):
    """
    The full RAG pipeline:
    1. Search ChromaDB for relevant context
    2. Build prompt with context + question
    3. Call Groq API
    4. Return grounded answer with sources
    """
    if not GROQ_API_KEY:
        return {
            "answer": (
                "⚠️ Groq API key not configured. "
                "Please add your GROQ_API_KEY to the .env file."
            ),
            "sources": [],
            "context_used": []
        }

    from groq import Groq

    # Step 1 — Retrieve relevant context
    relevant_chunks = search_knowledge(question, n_results=5)
    context_text = "\n\n---\n\n".join([doc for doc, meta in relevant_chunks])
    sources = list({meta.get("name", meta.get("topic", "VaxGuide")) for doc, meta in relevant_chunks})

    # Step 2 — Build system prompt
    system_prompt = """You are VaxGuide AI, a public health assistant built by a physician-epidemiologist.
You help people understand vaccines, communicable diseases, and immunization schedules in California.

CRITICAL RULES:
1. Answer ONLY using the context provided below — do not use outside knowledge
2. If the context does not contain enough information, say so clearly
3. Always recommend consulting a healthcare provider for personal medical decisions
4. Cite CDPH or CDC when referencing guidelines
5. Be clear, compassionate, and use plain language — your users are the general public
6. If someone describes an emergency (difficulty breathing, severe rash), tell them to call 911 first

CONTEXT FROM CDPH/CDC GUIDELINES:
""" + context_text + """

Answer the user's question based only on this context. Be specific and helpful.
If recommending vaccination, include where to get vaccinated when relevant."""

    # Step 3 — Call Groq API
    client = Groq(api_key=GROQ_API_KEY)

    messages = [{"role": "system", "content": system_prompt}]

    # Include conversation history for multi-turn chat
    if conversation_history:
        messages.extend(conversation_history)

    messages.append({"role": "user", "content": question})

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages,
            max_tokens=800,
            temperature=0.1,
        )
        answer = response.choices[0].message.content

    except Exception as e:
        err = str(e)
        if "401" in err or "invalid_api_key" in err.lower():
            answer = (
                "🔑 **API Key Error:** Your Groq API key appears to be invalid or expired. "
                "Please go to console.groq.com, create a new API key, then in your terminal run:\n\n"
                "`export GROQ_API_KEY=your_new_key_here`\n\n"
                "Then stop and restart the app with `streamlit run app.py`."
            )
        elif "429" in err or "rate_limit" in err.lower():
            answer = (
                "⏳ **Rate Limit Reached:** The free Groq tier allows 30 requests per minute. "
                "Please wait **60 seconds** and try again — your limit will reset automatically. "
                "This is normal for a free API key during active use."
            )
        elif "503" in err or "unavailable" in err.lower():
            answer = (
                "🔧 **Service Temporarily Unavailable:** Groq's servers are busy right now. "
                "Please try again in a moment."
            )
        else:
            answer = (
                f"⚠️ **Unexpected error:** {err}\n\n"
                "Please check your API key and internet connection, then try again."
            )

    return {
        "answer": answer,
        "sources": sources,
        "context_used": [meta for doc, meta in relevant_chunks]
    }