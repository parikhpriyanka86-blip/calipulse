# data/vax_agent.py
# =========================================
# M7 — True LangChain/LangGraph Agent
# =========================================
# Uses LangGraph's create_react_agent (LangChain 1.x+)
# 
# What makes this genuinely agentic:
# 1. TOOLS — LLM calls Python functions autonomously
# 2. ReAct LOOP — Thought → Action → Observation → repeat
# 3. AUTONOMOUS DECISIONS — LLM decides which tools to use and in what order
# =========================================

import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_core.tools import tool
from langchain_groq import ChatGroq
from langgraph.prebuilt import create_react_agent
from langchain_core.messages import HumanMessage, AIMessage

load_dotenv(dotenv_path=Path(__file__).parent.parent / ".env", override=True)


# ══════════════════════════════════════════════════════════════════════════════
#  TOOL DEFINITIONS
#  Each @tool is a Python function the LLM can call autonomously.
#  The docstring tells the LLM WHEN and WHY to use each tool.
# ══════════════════════════════════════════════════════════════════════════════

@tool
def search_disease_and_vaccine_guidelines(query: str) -> str:
    """Search CDPH and CDC disease and vaccine guidelines.
    Use this for questions about diseases, vaccines, schedules,
    immunization recommendations, outbreaks, or PEP protocols.
    Input: plain English search query."""
    try:
        from data.rag_engine import search_knowledge
        chunks = search_knowledge(query, n_results=4)
        if not chunks:
            return "No relevant guidelines found."
        return "\n\n".join([
            f"[Source: {meta.get('name', meta.get('topic', 'CDPH/CDC'))}]\n{doc}"
            for doc, meta in chunks
        ])
    except Exception as e:
        return f"Error searching guidelines: {str(e)}"


@tool
def get_current_outbreak_status(disease_name: str) -> str:
    """Get current outbreak situation for a disease in California and the US.
    Use when asked about current disease activity or outbreaks.
    Input: disease name e.g. 'measles', 'pertussis', 'influenza', 'rsv', 'mpox'"""
    try:
        from data.diseases import DISEASES
        name_map = {
            "flu": "influenza", "whooping cough": "pertussis",
            "covid": "covid19", "covid-19": "covid19",
            "tb": "tuberculosis", "monkeypox": "mpox",
            "west nile": "west_nile", "valley fever": "valley_fever",
        }
        search = name_map.get(disease_name.lower().strip(),
                              disease_name.lower().strip())
        disease = next(
            (d for d in DISEASES
             if d["id"] == search or search in d["name"].lower()
             or search in d["id"]),
            None
        )
        if not disease:
            return (f"'{disease_name}' not found. Available: "
                    + ", ".join([d["name"] for d in DISEASES]))
        return (
            f"DISEASE: {disease['name']}\n"
            f"KEY STAT: {disease['hero_stat']} — {disease['hero_context']}\n"
            f"US SITUATION: {disease['current_situation']}\n"
            f"CALIFORNIA: {disease['ca_situation']}\n"
            f"SEVERITY: {disease['severity']}\n"
            f"VACCINE AVAILABLE: {'Yes' if disease['vaccine_available'] else 'No'}"
        )
    except Exception as e:
        return f"Error: {str(e)}"


@tool
def get_vaccine_schedule_by_age(age_description: str) -> str:
    """Get recommended vaccines based on age or pregnancy status.
    Use when user mentions their age, child's age, or pregnancy.
    Input: e.g. '6 months', '2 years', '11 years', '32 weeks pregnant',
    '65 years old', 'newborn', 'adult'"""
    try:
        import re
        age_lower = age_description.lower().strip()

        # Pregnancy
        if "pregnant" in age_lower or "pregnancy" in age_lower:
            m = re.search(r'(\d+)\s*week', age_lower)
            weeks = int(m.group(1)) if m else 20
            return (
                f"PREGNANCY VACCINES ({weeks} weeks):\n"
                f"• Flu — any trimester, get now\n"
                f"• COVID-19 — any trimester\n"
                + (f"• Tdap — YES, you are in the 27-36 week window. "
                   f"Get NOW — 90% effective at preventing infant hospitalization\n"
                   if 27 <= weeks <= 36 else
                   f"• Tdap — give at 27-36 weeks (currently {weeks} weeks)\n")
                + (f"• RSV vaccine (Abrysvo) — YES, 32-36 week window\n"
                   if 32 <= weeks <= 36 else
                   f"• RSV vaccine (Abrysvo) — give at 32-36 weeks\n")
                + f"• NOT safe during pregnancy: MMR, Varicella\n"
                f"• Book at: MyTurn.ca.gov or your OB/GYN"
            )

        # Parse age to months
        months = None
        if any(w in age_lower for w in ["newborn", "birth"]):
            months = 0
        elif "month" in age_lower:
            m = re.search(r'(\d+)', age_lower)
            months = int(m.group(1)) if m else None
        elif "year" in age_lower:
            m = re.search(r'(\d+)', age_lower)
            months = int(m.group(1)) * 12 if m else None
        elif age_lower in ["adult"]:
            months = 300
        elif age_lower in ["senior", "elderly"]:
            months = 792
        else:
            m = re.search(r'(\d+)', age_lower)
            if m:
                n = int(m.group(1))
                months = n if n <= 24 else n * 12

        if months is None:
            return "Please specify age more clearly e.g. '6 months', '5 years', '65 years old'"

        from data.vfc_agent import get_vaccines_due
        vaccines = get_vaccines_due(months)
        yrs = months // 12
        mo = months % 12
        age_str = (f"{months} months" if months < 24
                   else f"{yrs} years" + (f" {mo} months" if mo else ""))

        if not vaccines:
            return f"No specific vaccines identified for {age_str}. Consult your provider."

        result = f"VACCINES DUE AT {age_str.upper()}:\n"
        for vaccine, note in vaccines:
            result += f"• {vaccine}: {note}\n"
        result += f"\nBook: MyTurn.ca.gov | Free VFC: 1-877-243-8832"
        return result
    except Exception as e:
        return f"Error: {str(e)}"


@tool
def find_vaccine_providers(location: str) -> str:
    """Find VFC clinics and vaccine providers near a California location.
    Use when user asks where to get vaccinated or mentions a city/county/ZIP.
    Input: city name, county name, or ZIP code."""
    try:
        from data.provider_db import search_providers, init_provider_db
        init_provider_db()

        city_to_county = {
            "hollister": "San Benito", "san jose": "Santa Clara",
            "oakland": "Alameda", "san francisco": "San Francisco",
            "los angeles": "Los Angeles", "san diego": "San Diego",
            "sacramento": "Sacramento", "fresno": "Fresno",
            "bakersfield": "Kern", "salinas": "Monterey",
            "santa rosa": "Sonoma", "stockton": "San Joaquin",
            "modesto": "Stanislaus", "redding": "Shasta",
            "napa": "Napa", "fairfield": "Solano",
        }

        loc_lower = location.lower().strip()
        county = None
        for city, c in city_to_county.items():
            if city in loc_lower:
                county = c
                break

        if not county:
            ca_counties = [
                "Alameda","Butte","Contra Costa","El Dorado","Fresno",
                "Humboldt","Imperial","Kern","Los Angeles","Marin",
                "Merced","Monterey","Napa","Orange","Placer","Riverside",
                "Sacramento","San Benito","San Bernardino","San Diego",
                "San Francisco","San Joaquin","San Mateo","Santa Barbara",
                "Santa Clara","Shasta","Solano","Sonoma","Stanislaus",
                "Tulare","Ventura","Yolo"
            ]
            for c in ca_counties:
                if c.lower() in loc_lower:
                    county = c
                    break

        results = search_providers(county=county, vfc_only=True)

        if not results:
            return (f"No VFC providers found for '{location}' in our database.\n"
                    f"• MyTurn.ca.gov — search by ZIP\n"
                    f"• VFC Hotline: 1-877-243-8832\n"
                    f"• CDPH: eziz.cdph.ca.gov")

        out = f"VFC PROVIDERS NEAR {location.upper()} ({len(results)} found):\n\n"
        for p in results[:3]:
            out += (
                f"🏥 {p['name']} ({p['type']})\n"
                + (f"   {p['address']}, {p['city']}\n" if p.get('address') else "")
                + (f"   📞 {p['phone']}\n" if p.get('phone') else "")
                + (f"   🕐 {p['hours']}\n" if p.get('hours') else "")
                + ("   ✅ VFC free vaccines\n" if p['vfc_enrolled'] else "")
                + ("   💚 Uninsured welcome\n" if p['accepts_uninsured'] else "")
                + ("   🇲🇽 Spanish-speaking\n" if p['spanish'] else "")
                + "\n"
            )
        out += "📅 Book: MyTurn.ca.gov | 🆓 VFC: 1-877-243-8832"
        return out
    except Exception as e:
        return f"Error: {str(e)}"


@tool
def check_vfc_eligibility_tool(profile: str) -> str:
    """Check if a child qualifies for free VFC vaccines.
    Use when user asks about free vaccines or mentions insurance status.
    Input: profile description e.g. 'child age 3 uninsured' or
    '5 year old on Medi-Cal' or '8 month old private insurance'"""
    try:
        import re
        p = profile.lower()

        m = re.search(r'(\d+)\s*(?:year|yr)', p)
        if m:
            age_years = int(m.group(1))
        else:
            m = re.search(r'(\d+)\s*month', p)
            age_years = int(m.group(1)) // 12 if m else 5

        if any(w in p for w in ["medi-cal","medicaid","medi cal"]):
            insurance = "Medicaid / Medi-Cal"
        elif any(w in p for w in ["uninsured","no insurance","no coverage"]):
            insurance = "Uninsured"
        elif any(w in p for w in ["underinsured","doesn't cover","does not cover"]):
            insurance = "Underinsured (insurance doesn't cover vaccines)"
        else:
            insurance = "Private insurance (fully covered)"

        native = any(w in p for w in
                     ["native american","alaska native","american indian"])

        from data.vfc_agent import check_vfc_eligibility
        eligible, reason = check_vfc_eligibility(age_years, insurance, native)

        return (
            f"VFC ELIGIBILITY:\n"
            f"Age: {age_years} years | Insurance: {insurance}\n"
            f"Result: {'✅ ELIGIBLE — FREE vaccines' if eligible else '❌ May not qualify'}\n"
            f"Reason: {reason}\n"
            + ("Next step: Call 1-877-243-8832 or visit eziz.cdph.ca.gov"
               if eligible else
               "Next step: Ask your insurance or pediatrician about vaccine coverage")
        )
    except Exception as e:
        return f"Error: {str(e)}"


# ══════════════════════════════════════════════════════════════════════════════
#  BUILD AND RUN THE AGENT
# ══════════════════════════════════════════════════════════════════════════════

def run_agent(question: str):
    """
    Run the LangGraph ReAct agent.
    The agent autonomously decides which tools to call and in what order.
    Returns the final answer plus all intermediate reasoning steps.
    """
    api_key = os.environ.get("GROQ_API_KEY", "")
    if not api_key:
        return {
            "answer": ("⚠️ Groq API key not configured. "
                      "Add GROQ_API_KEY to your .env file."),
            "steps": [], "error": "no_key"
        }

    try:
        llm = ChatGroq(
            api_key=api_key,
            model="llama-3.3-70b-versatile",
            temperature=0.1,
        )

        tools = [
            search_disease_and_vaccine_guidelines,
            get_current_outbreak_status,
            get_vaccine_schedule_by_age,
            find_vaccine_providers,
            check_vfc_eligibility_tool,
        ]

        # System prompt — agent's core instructions
        system_prompt = """You are VaxGuide Agent, an expert public health AI assistant 
built by a physician-epidemiologist at San Benito County, California.

You have 5 tools available. ALWAYS use tools before answering — never rely on memory alone.

For questions involving a person (age, location, pregnancy, insurance):
1. Use get_vaccine_schedule_by_age if age or pregnancy mentioned
2. Use check_vfc_eligibility_tool if insurance or free vaccines mentioned
3. Use find_vaccine_providers if location mentioned
4. Use get_current_outbreak_status if asking about current disease activity
5. Use search_disease_and_vaccine_guidelines for any clinical questions

Always cite CDPH or CDC. Recommend consulting a healthcare provider for personal decisions.
If emergency symptoms described, say CALL 911 first.
Be warm, clear, and use plain language."""

        # Create agent using LangGraph
        agent = create_react_agent(
            llm,
            tools,
            prompt=system_prompt,
        )

        # Run the agent — this is where autonomous reasoning happens
        result = agent.invoke({
            "messages": [HumanMessage(content=question)]
        })

        # Extract final answer and all tool calls made
        messages = result.get("messages", [])
        final_answer = ""
        steps = []

        for msg in messages:
            # Tool calls made by the agent
            if hasattr(msg, 'tool_calls') and msg.tool_calls:
                for tc in msg.tool_calls:
                    steps.append({
                        "tool": tc["name"],
                        "input": tc["args"].get(
                            list(tc["args"].keys())[0], "")
                            if tc["args"] else "",
                        "output": ""
                    })
            # Tool results
            elif hasattr(msg, 'name') and msg.name:
                if steps and not steps[-1]["output"]:
                    steps[-1]["output"] = str(msg.content)[:300]
            # Final AI response
            elif isinstance(msg, AIMessage) and not hasattr(msg, 'tool_calls'):
                if msg.content and not (
                    hasattr(msg, 'tool_calls') and msg.tool_calls
                ):
                    final_answer = msg.content

        # Get last AI message as final answer
        for msg in reversed(messages):
            if isinstance(msg, AIMessage):
                tc = getattr(msg, 'tool_calls', None)
                if not tc and msg.content:
                    final_answer = msg.content
                    break

        return {
            "answer": final_answer or "I was unable to generate an answer. Please try again.",
            "steps": steps,
            "error": None
        }

    except Exception as e:
        err = str(e)
        if "429" in err or "rate_limit" in err.lower():
            return {
                "answer": "⏳ Rate limit reached. Please wait 60 seconds and try again.",
                "steps": [], "error": "rate_limit"
            }
        elif "401" in err:
            return {
                "answer": "🔑 Invalid API key. Run: export GROQ_API_KEY=your_key then restart.",
                "steps": [], "error": "auth"
            }
        return {
            "answer": f"⚠️ Agent error: {err}",
            "steps": [], "error": err
        }