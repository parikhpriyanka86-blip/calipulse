# data/vfc_agent.py
# =========================================
# M8 — VFC Eligibility Checker Agent
# Replicates your R Shiny VFC tool in Python + AI
# =========================================

import os
from groq import Groq
from dotenv import load_dotenv
from pathlib import Path

load_dotenv(dotenv_path=Path(__file__).parent.parent / ".env", override=True)

GROQ_API_KEY = os.environ.get("GROQ_API_KEY", "")

# ── VFC eligibility logic ──────────────────────────────────────────────────────
def check_vfc_eligibility(age_years, insurance_status, native_american=False):
    """
    Determine VFC eligibility based on ACIP/CDPH criteria.
    Returns eligibility status and reason.
    """
    if age_years >= 19:
        return False, "VFC covers children under 19 years old only."

    if insurance_status == "Medicaid / Medi-Cal":
        return True, "Eligible — Medi-Cal/Medicaid enrollees qualify for VFC regardless of other factors."

    if insurance_status == "Uninsured":
        return True, "Eligible — Uninsured children qualify for VFC at federally qualified health centers and rural health clinics."

    if native_american:
        return True, "Eligible — American Indian and Alaska Native children qualify for VFC."

    if insurance_status == "Underinsured (insurance doesn't cover vaccines)":
        return True, "Eligible — Underinsured children qualify for VFC at federally qualified health centers (FQHCs) and rural health clinics only."

    return False, "Based on the information provided, this child may not qualify for VFC. Private insurance typically covers vaccines — check with your insurance provider or pediatrician."


def get_vaccines_due(age_months):
    """
    Returns list of vaccines due at this age based on ACIP/CDPH schedule.
    """
    due = []

    if age_months <= 1:
        due.append(("Hepatitis B (HepB)", "Dose 1 — should be given at birth"))

    if age_months >= 1 and age_months <= 2:
        due.append(("Hepatitis B (HepB)", "Dose 2 — due at 1-2 months"))

    if age_months >= 2 and age_months <= 4:
        due.extend([
            ("DTaP", "Dose 1 — due at 2 months"),
            ("Hib", "Dose 1 — due at 2 months"),
            ("Pneumococcal (PCV)", "Dose 1 — due at 2 months"),
            ("Rotavirus", "Dose 1 — oral, due at 2 months"),
            ("Polio (IPV)", "Dose 1 — due at 2 months"),
        ])

    if age_months >= 4 and age_months <= 6:
        due.extend([
            ("DTaP", "Dose 2 — due at 4 months"),
            ("Hib", "Dose 2 — due at 4 months"),
            ("Pneumococcal (PCV)", "Dose 2 — due at 4 months"),
            ("Rotavirus", "Dose 2 — due at 4 months"),
            ("Polio (IPV)", "Dose 2 — due at 4 months"),
        ])

    if age_months >= 6 and age_months <= 8:
        due.extend([
            ("DTaP", "Dose 3 — due at 6 months"),
            ("Hib", "Dose 3 — due at 6 months (some brands)"),
            ("Pneumococcal (PCV)", "Dose 3 — due at 6 months"),
            ("Hepatitis B (HepB)", "Dose 3 — due at 6-18 months"),
            ("Polio (IPV)", "Dose 3 — due at 6-18 months"),
            ("Influenza (Flu)", "First dose at 6 months — 2 doses first season, 1 dose annually after"),
            ("COVID-19", "First dose at 6 months — check current schedule with provider"),
        ])

    if age_months >= 12 and age_months <= 15:
        due.extend([
            ("MMR", "Dose 1 — due at 12-15 months"),
            ("Varicella", "Dose 1 — due at 12-15 months"),
            ("Hepatitis A (HepA)", "Dose 1 — due at 12-23 months"),
            ("Hib", "Final dose — due at 12-15 months"),
            ("Pneumococcal (PCV)", "Final dose — due at 12-15 months"),
            ("DTaP", "Dose 4 — due at 15-18 months"),
        ])

    if age_months >= 24 and age_months <= 30:
        due.append(("Hepatitis A (HepA)", "Dose 2 — due 6 months after Dose 1"))

    if age_months >= 48 and age_months <= 72:
        due.extend([
            ("DTaP", "Dose 5 — due at 4-6 years"),
            ("Polio (IPV)", "Dose 4 — due at 4-6 years"),
            ("MMR", "Dose 2 — due at 4-6 years"),
            ("Varicella", "Dose 2 — due at 4-6 years"),
        ])

    if age_months >= 132 and age_months <= 144:  # 11-12 years
        due.extend([
            ("Tdap", "Booster — required for 7th grade in California"),
            ("HPV", "Dose 1 of 2 — recommended at 11-12 years"),
            ("Meningococcal (MenACWY)", "Dose 1 — recommended at 11-12 years"),
        ])

    if age_months >= 192 and age_months <= 204:  # 16 years
        due.extend([
            ("Meningococcal (MenACWY)", "Booster — due at 16 years"),
            ("Meningococcal B (MenB)", "Based on shared decision with provider"),
        ])

    # Annual vaccines for all ages
    due.append(("Influenza (Flu)", "Annual — everyone 6 months and older"))
    due.append(("COVID-19", "Annual updated formula — everyone 6 months and older"))

    return due


def generate_vfc_report(name, age_years, age_months, insurance,
                        zip_code, eligible, eligibility_reason, vaccines_due):
    """
    Use Groq to generate a personalized, plain-language VFC report.
    This is what makes it an 'AI agent' not just a calculator.
    """
    if not GROQ_API_KEY:
        return None

    client = Groq(api_key=GROQ_API_KEY)

    vaccines_text = "\n".join([f"- {v[0]}: {v[1]}" for v in vaccines_due[:10]])

    prompt = f"""You are a helpful public health assistant. Write a warm, clear, plain-language summary for a parent.

Child: {name}, {age_years} years old ({age_months} months)
Insurance: {insurance}
ZIP code: {zip_code}
VFC Eligible: {'YES' if eligible else 'NO'}
Eligibility reason: {eligibility_reason}

Vaccines currently due based on age:
{vaccines_text}

Write a short (3-4 paragraph) personalized message that:
1. Explains clearly whether the child qualifies for free VFC vaccines
2. Lists which vaccines are most important to get now
3. Tells them exactly where to go (mention myturn.ca.gov, their pediatrician, or county health dept)
4. Ends with an encouraging, supportive note

Use simple language. Be warm and supportive. No medical jargon."""

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=500,
            temperature=0.3,
        )
        return response.choices[0].message.content
    except Exception as e:
        err = str(e)
        if "429" in err or "rate_limit" in err.lower():
            return (
                "⏳ Rate limit reached — please wait 60 seconds and resubmit. "
                "Your Groq free tier resets automatically every minute."
            )
        elif "401" in err:
            return (
                "🔑 Invalid API key. Please run: "
                "export GROQ_API_KEY=your_new_key  then restart the app."
            )
        return f"⚠️ Could not generate AI summary: {err}"