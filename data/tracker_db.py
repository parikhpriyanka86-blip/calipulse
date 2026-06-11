# data/tracker_db.py
# =========================================
# SQLite database for My Health Tracker
# Handles all database operations
# Like a data access layer in production systems
# =========================================

import sqlite3
import os
from datetime import datetime, date

# Database file lives in the vaxguide folder
DB_PATH = os.path.join(os.path.dirname(__file__), "..", "vaxguide_tracker.db")


def get_connection():
    """Get a database connection. Like DBI::dbConnect() in R."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # rows behave like dicts
    return conn


def init_db():
    """
    Create all tables if they don't exist.
    Safe to call every time app starts — won't overwrite data.
    Like CREATE TABLE IF NOT EXISTS in SQL.
    """
    conn = get_connection()
    c = conn.cursor()

    # Table 1: families
    c.execute("""
        CREATE TABLE IF NOT EXISTS families (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            name      TEXT NOT NULL,
            created_at TEXT DEFAULT (datetime('now'))
        )
    """)

    # Table 2: members (each belongs to a family)
    c.execute("""
        CREATE TABLE IF NOT EXISTS members (
            id           INTEGER PRIMARY KEY AUTOINCREMENT,
            family_id    INTEGER NOT NULL,
            name         TEXT NOT NULL,
            date_of_birth TEXT NOT NULL,
            relationship TEXT NOT NULL,
            sex          TEXT,
            created_at   TEXT DEFAULT (datetime('now')),
            FOREIGN KEY (family_id) REFERENCES families(id)
        )
    """)

    # Table 3: vaccines received (each belongs to a member)
    c.execute("""
        CREATE TABLE IF NOT EXISTS vaccines_received (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            member_id     INTEGER NOT NULL,
            vaccine_name  TEXT NOT NULL,
            date_given    TEXT NOT NULL,
            provider      TEXT,
            lot_number    TEXT,
            notes         TEXT,
            next_due_date TEXT,
            created_at    TEXT DEFAULT (datetime('now')),
            FOREIGN KEY (member_id) REFERENCES members(id)
        )
    """)

    conn.commit()
    conn.close()


# ── FAMILY operations ─────────────────────
def create_family(name):
    conn = get_connection()
    c = conn.cursor()
    c.execute("INSERT INTO families (name) VALUES (?)", (name,))
    family_id = c.lastrowid
    conn.commit()
    conn.close()
    return family_id


def get_all_families():
    conn = get_connection()
    c = conn.cursor()
    families = c.execute("SELECT * FROM families ORDER BY name").fetchall()
    conn.close()
    return [dict(f) for f in families]


def get_family(family_id):
    conn = get_connection()
    c = conn.cursor()
    f = c.execute("SELECT * FROM families WHERE id=?", (family_id,)).fetchone()
    conn.close()
    return dict(f) if f else None


# ── MEMBER operations ─────────────────────
def add_member(family_id, name, dob, relationship, sex):
    conn = get_connection()
    c = conn.cursor()
    c.execute("""
        INSERT INTO members (family_id, name, date_of_birth, relationship, sex)
        VALUES (?, ?, ?, ?, ?)
    """, (family_id, name, dob, relationship, sex))
    member_id = c.lastrowid
    conn.commit()
    conn.close()
    return member_id


def get_family_members(family_id):
    conn = get_connection()
    c = conn.cursor()
    members = c.execute(
        "SELECT * FROM members WHERE family_id=? ORDER BY date_of_birth",
        (family_id,)
    ).fetchall()
    conn.close()
    return [dict(m) for m in members]


def delete_member(member_id):
    conn = get_connection()
    c = conn.cursor()
    c.execute("DELETE FROM vaccines_received WHERE member_id=?", (member_id,))
    c.execute("DELETE FROM members WHERE id=?", (member_id,))
    conn.commit()
    conn.close()


# ── VACCINE operations ────────────────────
def log_vaccine(member_id, vaccine_name, date_given, provider,
                lot_number, notes, next_due_date):
    conn = get_connection()
    c = conn.cursor()
    c.execute("""
        INSERT INTO vaccines_received
        (member_id, vaccine_name, date_given, provider, lot_number, notes, next_due_date)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (member_id, vaccine_name, date_given, provider,
          lot_number, notes, next_due_date))
    conn.commit()
    conn.close()


def get_member_vaccines(member_id):
    conn = get_connection()
    c = conn.cursor()
    vaccines = c.execute("""
        SELECT * FROM vaccines_received
        WHERE member_id=?
        ORDER BY date_given DESC
    """, (member_id,)).fetchall()
    conn.close()
    return [dict(v) for v in vaccines]


def delete_vaccine(vaccine_id):
    conn = get_connection()
    c = conn.cursor()
    c.execute("DELETE FROM vaccines_received WHERE id=?", (vaccine_id,))
    conn.commit()
    conn.close()


def get_all_family_vaccines(family_id):
    """Get all vaccines for all members of a family — for export."""
    conn = get_connection()
    c = conn.cursor()
    rows = c.execute("""
        SELECT m.name as member_name, m.date_of_birth, m.relationship,
               v.vaccine_name, v.date_given, v.provider,
               v.lot_number, v.notes, v.next_due_date
        FROM vaccines_received v
        JOIN members m ON v.member_id = m.id
        WHERE m.family_id = ?
        ORDER BY m.name, v.date_given DESC
    """, (family_id,)).fetchall()
    conn.close()
    return [dict(r) for r in rows]


# ── HELPER: calculate age ─────────────────
def calc_age(dob_str):
    """Calculate age in years from date string YYYY-MM-DD."""
    try:
        dob = datetime.strptime(dob_str, "%Y-%m-%d").date()
        today = date.today()
        age = today.year - dob.year
        if (today.month, today.day) < (dob.month, dob.day):
            age -= 1
        return age
    except Exception:
        return None


def calc_age_months(dob_str):
    """Calculate age in months — for infant vaccine schedules."""
    try:
        dob = datetime.strptime(dob_str, "%Y-%m-%d").date()
        today = date.today()
        months = (today.year - dob.year) * 12 + (today.month - dob.month)
        return months
    except Exception:
        return None


# ── HELPER: check overdue vaccines ────────
def get_overdue_vaccines(member_id, dob_str, sex):
    """
    Compare member's logged vaccines against recommended schedule.
    Returns list of overdue vaccines with urgency level.
    """
    received = get_member_vaccines(member_id)
    received_names = [v["vaccine_name"].lower() for v in received]
    age_years = calc_age(dob_str)
    age_months = calc_age_months(dob_str)

    if age_years is None:
        return []

    overdue = []

    # Check each recommended vaccine against what's been logged
    schedule_checks = [
        # (vaccine_name, min_age_months, display_name, urgency, reason)
        ("hepatitis b", 0, "Hepatitis B (HepB)", "high",
         "First dose at birth — required before kindergarten"),
        ("dtap", 2, "DTaP (Whooping Cough)", "high",
         "5-dose series starting at 2 months — required for school entry"),
        ("hib", 2, "Hib", "medium",
         "Protects against bacterial meningitis in young children"),
        ("pcv", 2, "Pneumococcal (PCV)", "medium",
         "Protects against pneumonia and meningitis"),
        ("rotavirus", 2, "Rotavirus", "medium",
         "Oral vaccine — prevents severe diarrhea in infants"),
        ("ipv", 2, "Polio (IPV)", "high",
         "4-dose series — required for school entry"),
        ("mmr", 12, "MMR (Measles, Mumps, Rubella)", "high",
         "2 doses required — critical during current measles outbreak"),
        ("varicella", 12, "Varicella (Chickenpox)", "medium",
         "2 doses required — required for school entry in California"),
        ("hepatitis a", 12, "Hepatitis A (HepA)", "medium",
         "2-dose series starting at 12 months"),
        ("influenza", 6, "Influenza (Annual Flu)", "high",
         "Annual vaccine — everyone 6 months+ needs one every year"),
        ("covid", 6, "COVID-19", "medium",
         "Annual updated formula recommended for all ages 6 months+"),
    ]

    # Adult-specific vaccines
    if age_years >= 11:
        schedule_checks.append(
            ("tdap", 132, "Tdap Booster", "high",
             "Required for 7th grade in California — immunity wanes every 3–5 years"))
    if age_years >= 11:
        schedule_checks.append(
            ("hpv", 132, "HPV Vaccine", "medium",
             "Prevents 6 types of cancer — recommended 11–26 years"))
    if age_years >= 11:
        schedule_checks.append(
            ("meningococcal", 132, "Meningococcal (MenACWY)", "medium",
             "Required for college entry — protects against bacterial meningitis"))
    if age_years >= 50:
        schedule_checks.append(
            ("shingles", 600, "Shingles (Shingrix)", "high",
             "2 doses — 1 in 3 people get shingles. 97% effective"))
    if age_years >= 65:
        schedule_checks.append(
            ("pneumococcal", 780, "Pneumococcal (PCV20)", "high",
             "1 dose for adults 65+ — prevents the most common bacterial pneumonia"))
    if age_years >= 60:
        schedule_checks.append(
            ("rsv vaccine", 720, "RSV Vaccine", "medium",
             "Adults 60+ — 1 dose, do not repeat"))

    for vaccine_key, min_months, display_name, urgency, reason in schedule_checks:
        if age_months < min_months:
            continue  # too young for this vaccine

        # Check if any logged vaccine matches this vaccine type
        is_received = any(
            vaccine_key in name for name in received_names
        )

        if not is_received:
            overdue.append({
                "vaccine": display_name,
                "urgency": urgency,
                "reason": reason,
            })

    return overdue