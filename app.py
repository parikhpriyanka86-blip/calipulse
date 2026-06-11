# ─────────────────────────────────────────────────────────────────────────────
#  CaliPulse — California Public Health Intelligence Platform
#  Professional redesign: no emojis in nav/headers, enterprise color system,
#  clean typography, new Analytics page with CA county immunization data
# ─────────────────────────────────────────────────────────────────────────────

import streamlit as st
import os
import streamlit.components.v1 as components
from dotenv import load_dotenv
from pathlib import Path

env_path = Path(__file__).parent / ".env"
load_dotenv(dotenv_path=env_path, override=True)

import plotly.graph_objects as go
import plotly.express as px
import pandas as pd

st.set_page_config(
    page_title="CaliPulse — California Public Health Intelligence",
    page_icon="assets/favicon.png" if Path("assets/favicon.png").exists() else None,
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─────────────────────────────────────────────────────────────────────────────
#  DESIGN SYSTEM
#  Color palette: deep navy authority, clear blue action, semantic status colors
#  Typography: Inter for all text, Inter Mono for data labels
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Inter+Tight:wght@600;700;800&display=swap');

/* ── Reset & base ────────────────────────────────────────────────────────── */
html, body, [class*="css"], p, div, span, li, td, th, input, select, textarea {
  font-family: 'Inter', system-ui, -apple-system, sans-serif !important;
}

/* ── Sidebar ─────────────────────────────────────────────────────────────── */
section[data-testid="stSidebar"] {
  background: #0A2540 !important;
  border-right: 1px solid #0F3460;
}
section[data-testid="stSidebar"] * {
  color: #CBD5E1 !important;
}
section[data-testid="stSidebar"] .stRadio label {
  font-size: 0.85rem !important;
  font-weight: 500 !important;
  padding: 6px 0 !important;
  color: #94A3B8 !important;
  letter-spacing: 0.01em;
}
section[data-testid="stSidebar"] .stRadio label:hover {
  color: #FFFFFF !important;
}
section[data-testid="stSidebar"] [data-baseweb="radio"] input:checked + div {
  border-color: #3B82F6 !important;
}
section[data-testid="stSidebar"] hr {
  border-color: #1E3A5F !important;
  margin: 12px 0 !important;
}
section[data-testid="stSidebar"] .stMarkdown p {
  color: #64748B !important;
  font-size: 0.72rem !important;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  font-weight: 600;
}

/* ── Main content ────────────────────────────────────────────────────────── */
.main .block-container {
  padding: 2rem 2.5rem 3rem !important;
  max-width: 1280px;
}

/* ── Typography ──────────────────────────────────────────────────────────── */
h1, h2, h3 { font-family: 'Inter Tight', 'Inter', sans-serif !important; }

/* ── Page header ─────────────────────────────────────────────────────────── */
.cp-page-header {
  border-bottom: 2px solid #E1E8F0;
  padding-bottom: 16px;
  margin-bottom: 28px;
}
.cp-page-title {
  font-size: 1.6rem;
  font-weight: 800;
  color: #0A2540;
  letter-spacing: -0.02em;
  line-height: 1.15;
  font-family: 'Inter Tight', sans-serif;
}
.cp-page-subtitle {
  font-size: 0.85rem;
  color: #64748B;
  margin-top: 4px;
  font-weight: 400;
}
.cp-source-tag {
  display: inline-block;
  font-size: 0.7rem;
  font-weight: 600;
  color: #0066CC;
  background: #EFF6FF;
  border: 1px solid #BFDBFE;
  border-radius: 4px;
  padding: 2px 8px;
  margin-top: 6px;
  letter-spacing: 0.02em;
}

/* ── Stat cards ──────────────────────────────────────────────────────────── */
.cp-stat-card {
  background: #FFFFFF;
  border: 1px solid #E1E8F0;
  border-radius: 8px;
  padding: 18px 20px;
  border-top: 3px solid #0066CC;
}
.cp-stat-card.critical { border-top-color: #C0152A; }
.cp-stat-card.warning  { border-top-color: #B45309; }
.cp-stat-card.success  { border-top-color: #00875A; }
.cp-stat-card.info     { border-top-color: #0066CC; }
.cp-stat-value {
  font-size: 1.75rem;
  font-weight: 800;
  color: #0A2540;
  line-height: 1;
  letter-spacing: -0.03em;
  font-family: 'Inter Tight', sans-serif;
}
.cp-stat-label {
  font-size: 0.72rem;
  font-weight: 600;
  color: #64748B;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  margin-top: 5px;
}
.cp-stat-sub {
  font-size: 0.78rem;
  color: #94A3B8;
  margin-top: 3px;
}

/* ── Section label ───────────────────────────────────────────────────────── */
.cp-section-label {
  font-size: 0.7rem;
  font-weight: 700;
  color: #94A3B8;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  margin: 20px 0 8px;
}

/* ── Alert severity strips ───────────────────────────────────────────────── */
.cp-alert {
  border-left: 4px solid;
  padding: 14px 18px;
  border-radius: 0 6px 6px 0;
  margin-bottom: 10px;
  background: #FAFBFC;
}
.cp-alert.critical { border-color: #C0152A; background: #FEF2F2; }
.cp-alert.elevated { border-color: #B45309; background: #FFFBEB; }
.cp-alert.advisory { border-color: #0066CC; background: #EFF6FF; }
.cp-alert-level {
  font-size: 0.65rem;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.08em;
}
.cp-alert-title {
  font-size: 0.92rem;
  font-weight: 700;
  color: #0A2540;
  margin: 2px 0;
}
.cp-alert-sub {
  font-size: 0.78rem;
  color: #64748B;
}

/* ── Data cards ──────────────────────────────────────────────────────────── */
.cp-card {
  background: #FFFFFF;
  border: 1px solid #E1E8F0;
  border-radius: 8px;
  padding: 20px 22px;
  margin-bottom: 12px;
  transition: box-shadow 0.15s;
}
.cp-card:hover {
  box-shadow: 0 4px 16px rgba(10,37,64,0.08);
}
.cp-card-title {
  font-size: 0.95rem;
  font-weight: 700;
  color: #0A2540;
  margin-bottom: 4px;
}
.cp-card-meta {
  font-size: 0.78rem;
  color: #94A3B8;
  font-weight: 500;
  margin-bottom: 12px;
}

/* ── Badges / pills ──────────────────────────────────────────────────────── */
.cp-badge {
  display: inline-block;
  font-size: 0.7rem;
  font-weight: 700;
  padding: 3px 10px;
  border-radius: 4px;
  letter-spacing: 0.03em;
  margin: 0 4px 4px 0;
}
.cp-badge-green  { background: #D1FAE5; color: #065F46; }
.cp-badge-red    { background: #FEE2E2; color: #991B1B; }
.cp-badge-amber  { background: #FEF3C7; color: #92400E; }
.cp-badge-blue   { background: #DBEAFE; color: #1E40AF; }
.cp-badge-navy   { background: #EFF6FF; color: #0066CC; }
.cp-badge-gray   { background: #F1F5F9; color: #475569; }

/* ── Coverage meter bar ──────────────────────────────────────────────────── */
.cp-coverage-bar-bg {
  background: #E1E8F0;
  border-radius: 4px;
  height: 8px;
  width: 100%;
  margin-top: 6px;
}
.cp-coverage-bar-fill {
  height: 8px;
  border-radius: 4px;
  transition: width 0.4s;
}

/* ── Table styles ────────────────────────────────────────────────────────── */
.cp-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 0.84rem;
}
.cp-table th {
  background: #F7F9FC;
  color: #475569;
  font-weight: 600;
  font-size: 0.7rem;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  padding: 10px 14px;
  border-bottom: 2px solid #E1E8F0;
  text-align: left;
}
.cp-table td {
  padding: 10px 14px;
  border-bottom: 1px solid #F1F5F9;
  color: #1A2B3C;
  vertical-align: middle;
}
.cp-table tr:hover td { background: #F7F9FC; }

/* ── Info box ────────────────────────────────────────────────────────────── */
.cp-infobox {
  background: #F0F7FF;
  border: 1px solid #BFDBFE;
  border-left: 4px solid #0066CC;
  border-radius: 6px;
  padding: 14px 18px;
  font-size: 0.85rem;
  color: #1E3A5F;
  line-height: 1.6;
  margin: 12px 0;
}
.cp-infobox.success {
  background: #F0FDF4;
  border-color: #BBF7D0;
  border-left-color: #00875A;
  color: #14532D;
}
.cp-infobox.warning {
  background: #FFFBEB;
  border-color: #FDE68A;
  border-left-color: #B45309;
  color: #78350F;
}
.cp-infobox.critical {
  background: #FEF2F2;
  border-color: #FECACA;
  border-left-color: #C0152A;
  color: #7F1D1D;
}

/* ── Resource link card ──────────────────────────────────────────────────── */
.cp-resource {
  background: #FFFFFF;
  border: 1px solid #E1E8F0;
  border-radius: 6px;
  padding: 14px 16px;
  margin-bottom: 10px;
}
.cp-resource-title {
  font-size: 0.88rem;
  font-weight: 700;
  color: #0A2540;
  margin-bottom: 3px;
}
.cp-resource-desc {
  font-size: 0.78rem;
  color: #64748B;
  line-height: 1.5;
}

/* ── Vaccine schedule card ───────────────────────────────────────────────── */
.vc {
  background: #FFFFFF;
  border: 1px solid #E1E8F0;
  border-left: 5px solid #0066CC;
  border-radius: 8px;
  padding: 20px 22px 16px;
  margin-bottom: 16px;
  transition: box-shadow 0.12s;
}
.vc:hover { box-shadow: 0 4px 16px rgba(10,37,64,0.08); }
.vc-name  { font-size: 1.05rem; font-weight: 800; color: #0A2540; margin-bottom: 3px; }
.vc-meta  { font-size: 0.78rem; color: #94A3B8; font-weight: 500; margin-bottom: 10px; }
.d-chip   {
  display: inline-block;
  font-size: 0.74rem;
  font-weight: 500;
  background: #F1F5F9;
  color: #334155;
  padding: 3px 10px;
  border-radius: 4px;
  margin: 2px 4px 2px 0;
  border: 1px solid #E2E8F0;
}
.irow   { display: flex; gap: 8px; margin: 4px 0; align-items: flex-start; }
.irow-l {
  font-size: 0.7rem; font-weight: 700; color: #94A3B8;
  min-width: 108px; text-transform: uppercase; letter-spacing: 0.05em;
  padding-top: 2px; flex-shrink: 0;
}
.irow-v { font-size: 0.85rem; color: #334155; line-height: 1.5; }
.note-b {
  background: #EFF6FF; border-radius: 6px; padding: 9px 12px;
  font-size: 0.82rem; color: #1E40AF; margin-top: 10px;
  border-left: 3px solid #3B82F6; line-height: 1.5;
}
.guidance-b {
  background: #F0FDF4; border-radius: 6px; padding: 10px 12px;
  font-size: 0.82rem; color: #14532D; margin-top: 10px;
  border-left: 3px solid #00875A; line-height: 1.5;
}
.guidance-b a { color: #00875A; font-weight: 700; }
.stage-hdr {
  border-radius: 6px; padding: 12px 18px; margin: 18px 0 12px;
  font-size: 1rem; font-weight: 700; display: flex;
  align-items: center; gap: 8px; border-left: 5px solid;
}

/* ── Analytics specific ──────────────────────────────────────────────────── */
.cp-coverage-legend {
  display: flex; gap: 16px; flex-wrap: wrap;
  margin: 8px 0 16px; font-size: 0.78rem;
}
.cp-legend-dot {
  width: 10px; height: 10px; border-radius: 50%;
  display: inline-block; margin-right: 4px;
}
.cp-risk-row {
  display: flex; justify-content: space-between; align-items: center;
  padding: 8px 0; border-bottom: 1px solid #F1F5F9; font-size: 0.84rem;
}
.cp-risk-row:last-child { border-bottom: none; }

/* ── Streamlit overrides ─────────────────────────────────────────────────── */
.stTabs [data-baseweb="tab-list"] {
  gap: 4px;
  border-bottom: 2px solid #E1E8F0 !important;
  background: transparent;
}
.stTabs [data-baseweb="tab"] {
  font-size: 0.82rem !important;
  font-weight: 600 !important;
  color: #64748B !important;
  padding: 8px 16px !important;
  border-radius: 6px 6px 0 0 !important;
  border: none !important;
  background: transparent !important;
}
.stTabs [aria-selected="true"] {
  color: #0066CC !important;
  background: #EFF6FF !important;
  border-bottom: 2px solid #0066CC !important;
}
div[data-testid="metric-container"] {
  background: #FFFFFF;
  border: 1px solid #E1E8F0;
  border-radius: 8px;
  padding: 16px 18px;
}
.stSelectbox > div > div {
  border-radius: 6px !important;
  border-color: #E1E8F0 !important;
  font-size: 0.85rem !important;
}
button[kind="primary"] {
  background: #0066CC !important;
  border-color: #0066CC !important;
  border-radius: 6px !important;
  font-weight: 600 !important;
}
button[kind="secondary"] {
  border-radius: 6px !important;
  border-color: #E1E8F0 !important;
  font-weight: 500 !important;
}
.stExpander {
  border: 1px solid #E1E8F0 !important;
  border-radius: 8px !important;
}

/* ── Disclaimer footer ───────────────────────────────────────────────────── */
.cp-disclaimer {
  background: #F7F9FC;
  border: 1px solid #E1E8F0;
  border-radius: 6px;
  padding: 12px 16px;
  font-size: 0.75rem;
  color: #64748B;
  line-height: 1.6;
  margin-top: 24px;
}
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────────────────
#  SIDEBAR NAVIGATION
# ─────────────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="padding: 8px 0 20px;">
      <div style="font-size: 1.3rem; font-weight: 800; color: #FFFFFF;
                  letter-spacing: -0.02em; font-family: 'Inter Tight', sans-serif;">
        CaliPulse
      </div>
      <div style="font-size: 0.7rem; color: #64748B; margin-top: 2px;
                  letter-spacing: 0.04em; text-transform: uppercase; font-weight: 600;">
        California Public Health Intelligence
      </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()
    st.markdown("Navigation")

    page = st.radio("", options=[
        "Home",
        "Vaccine Hub",
        "Disease Library",
        "Analytics",
        "Vaccine Safety",
        "School Compliance",
        "AI Health Advisor",
        "Resources"
    ], label_visibility="collapsed")

    st.divider()
    st.markdown("""
    <div style="font-size: 0.7rem; color: #475569; line-height: 1.7;">
      Data sources: CDC, CDPH, FDA<br>
      Updated: March 2026
    </div>
    """, unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────────────────
#  SHARED HELPERS
# ─────────────────────────────────────────────────────────────────────────────
def page_header(title, subtitle, source=None):
    src_html = f'<div class="cp-source-tag">{source}</div>' if source else ""
    st.markdown(f"""
    <div class="cp-page-header">
      <div class="cp-page-title">{title}</div>
      <div class="cp-page-subtitle">{subtitle}</div>
      {src_html}
    </div>
    """, unsafe_allow_html=True)


def stat_card(value, label, sub="", variant="info"):
    return f"""
    <div class="cp-stat-card {variant}">
      <div class="cp-stat-value">{value}</div>
      <div class="cp-stat-label">{label}</div>
      {"" if not sub else f'<div class="cp-stat-sub">{sub}</div>'}
    </div>
    """


def coverage_bar(pct, color="#0066CC"):
    return f"""
    <div class="cp-coverage-bar-bg">
      <div class="cp-coverage-bar-fill"
           style="width:{min(pct,100):.1f}%;background:{color};"></div>
    </div>
    """


def plotly_layout(fig, height=320, title=None):
    fig.update_layout(
        height=height,
        title=dict(text=title, font=dict(size=13, family="Inter Tight", color="#0A2540")) if title else None,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=16, t=40 if title else 16, b=40),
        font=dict(family="Inter", size=11, color="#475569"),
        xaxis=dict(showgrid=False, tickfont=dict(size=10), color="#94A3B8",
                   tickangle=0, showline=True, linecolor="#E1E8F0"),
        yaxis=dict(gridcolor="#F1F5F9", tickfont=dict(size=10), color="#94A3B8",
                   showline=False),
        legend=dict(font=dict(size=10), bgcolor="rgba(0,0,0,0)"),
    )
    return fig


# ─────────────────────────────────────────────────────────────────────────────
#  PAGE: HOME
# ─────────────────────────────────────────────────────────────────────────────
if page == "Home":

    # Hero
    st.markdown("""
    <div style="background: linear-gradient(135deg, #0A2540 0%, #0F3460 60%, #0066CC 100%);
                border-radius: 10px; padding: 40px 48px 36px; margin-bottom: 28px;
                position: relative; overflow: hidden;">
      <div style="position: absolute; right: 40px; top: 0; bottom: 0;
                  display: flex; align-items: center; opacity: 0.06;">
        <svg width="180" height="180" viewBox="0 0 100 100" fill="white">
          <path d="M50 5 L95 27.5 L95 72.5 L50 95 L5 72.5 L5 27.5 Z"/>
        </svg>
      </div>
      <div style="font-size: 0.7rem; font-weight: 700; color: #60A5FA;
                  text-transform: uppercase; letter-spacing: 0.12em; margin-bottom: 10px;">
        California Public Health Intelligence
      </div>
      <div style="font-size: 2.4rem; font-weight: 800; color: #FFFFFF;
                  line-height: 1.1; letter-spacing: -0.03em;
                  font-family: 'Inter Tight', sans-serif; margin-bottom: 10px;">
        CaliPulse
      </div>
      <div style="font-size: 1rem; color: #94A3B8; max-width: 560px; line-height: 1.65;">
        Real-time disease surveillance, immunization intelligence, and AI-powered
        public health guidance — grounded in CDPH and CDC data.
      </div>
      <div style="margin-top: 18px; display: flex; gap: 10px; flex-wrap: wrap;">
        <span style="background: rgba(255,255,255,0.1); border: 1px solid rgba(255,255,255,0.2);
               border-radius: 4px; padding: 4px 12px; font-size: 0.72rem;
               color: #CBD5E1; font-weight: 600;">CDC Verified Data</span>
        <span style="background: rgba(255,255,255,0.1); border: 1px solid rgba(255,255,255,0.2);
               border-radius: 4px; padding: 4px 12px; font-size: 0.72rem;
               color: #CBD5E1; font-weight: 600;">CDPH Aligned</span>
        <span style="background: rgba(255,255,255,0.1); border: 1px solid rgba(255,255,255,0.2);
               border-radius: 4px; padding: 4px 12px; font-size: 0.72rem;
               color: #CBD5E1; font-weight: 600;">AI-Powered Guidance</span>
        <span style="background: rgba(255,255,255,0.1); border: 1px solid rgba(255,255,255,0.2);
               border-radius: 4px; padding: 4px 12px; font-size: 0.72rem;
               color: #CBD5E1; font-weight: 600;">Updated March 2026</span>
      </div>
    </div>
    """, unsafe_allow_html=True)


    # ── Outbreak Alert Feed ───────────────────────────────────────────────────
    from data.outbreak_rag import get_alerts

    st.markdown("""
    <div style="display:flex;align-items:center;justify-content:space-between;
                margin:28px 0 6px;">
      <div>
        <div style="font-size:1.1rem;font-weight:800;color:#0A2540;
                    font-family:'Inter Tight',sans-serif;">
          Health Alert Feed
        </div>
        <div style="font-size:0.78rem;color:#94A3B8;margin-top:2px;">
          CDC Health Alert Network · CDPH Advisories · Updated March 2026
        </div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    if "show_all_alerts" not in st.session_state:
        st.session_state.show_all_alerts = False

    alerts, is_live = get_alerts(use_live=False)
    displayed = alerts if st.session_state.show_all_alerts else alerts[:4]

    for alert in displayed:
        lc = alert["level_color"]
        ca_html = (f'<span class="cp-badge cp-badge-blue">'
                   f'CA Cases: {alert["ca_cases"]:,}</span>'
                   if alert.get("ca_cases") else "")
        tag_html = "".join(
            f'<span class="cp-badge cp-badge-gray">{t}</span>'
            for t in alert.get("tags", [])[:3])
        source_badge = (
            '<span class="cp-badge cp-badge-red">CDC HAN</span>'
            if alert["source"] == "CDC HAN"
            else '<span class="cp-badge cp-badge-blue">CDPH</span>')

        st.markdown(f"""
        <div style="border-left:4px solid {lc};background:#FAFBFC;
                    border-radius:0 6px 6px 0;padding:14px 18px;
                    margin-bottom:10px;border:1px solid #E1E8F0;
                    border-left:4px solid {lc};">
          <div style="display:flex;align-items:center;gap:8px;margin-bottom:4px;">
            <span style="background:{lc};color:#fff;font-size:0.62rem;
                         font-weight:800;padding:2px 8px;border-radius:3px;
                         letter-spacing:0.07em;text-transform:uppercase;">
              {alert['level']}</span>
            {source_badge}
            <span style="font-size:0.74rem;color:#94A3B8;">{alert['date']}</span>
            {ca_html}
          </div>
          <div style="font-size:0.92rem;font-weight:700;color:#0A2540;
                      margin-bottom:4px;">{alert['disease']} — {alert['title']}</div>
          <div style="font-size:0.82rem;color:#475569;line-height:1.6;
                      margin-bottom:8px;">{alert['summary']}</div>
          <div style="font-size:0.78rem;background:#F0F7FF;border-left:3px solid #0066CC;
                      border-radius:0 4px 4px 0;padding:7px 12px;color:#1E3A5F;
                      margin-bottom:8px;line-height:1.5;">
            <strong>Recommended Action:</strong> {alert['action']}</div>
          <div>{tag_html}</div>
        </div>
        """, unsafe_allow_html=True)

    col_more, col_link = st.columns([1, 3])
    with col_more:
        btn_label = "Show fewer alerts" if st.session_state.show_all_alerts else f"Show all {len(alerts)} alerts"
        if st.button(btn_label, use_container_width=True):
            st.session_state.show_all_alerts = not st.session_state.show_all_alerts
            st.rerun()
    with col_link:
        st.link_button("View all CDC Health Alerts (HAN)",
                       "https://emergency.cdc.gov/han/",
                       use_container_width=False)

    st.divider()

    # Platform overview cards
    st.markdown("""
    <div style="font-size: 1.1rem; font-weight: 800; color: #0A2540;
                font-family: 'Inter Tight', sans-serif; margin: 28px 0 4px;">
      Platform Modules
    </div>
    <div style="font-size: 0.82rem; color: #94A3B8; margin-bottom: 18px;">
      Navigate using the sidebar or the cards below
    </div>
    """, unsafe_allow_html=True)

    e1, e2, e3, e4 = st.columns(4)
    for col, title, desc, accent in [
        (e1, "Vaccine Hub",
         "Complete CDPH vaccine schedules for every age group — childhood through seniors.",
         "#0066CC"),
        (e2, "Disease Library",
         "In-depth guides for 20+ communicable diseases with current CA situation data.",
         "#00875A"),
        (e3, "Analytics",
         "County-level immunization coverage, CA vs national benchmarks, and coverage gap analysis.",
         "#6D28D9"),
        (e4, "AI Health Advisor",
         "LangChain agent searches CDPH/CDC guidelines and finds providers near you.",
         "#B45309"),
    ]:
        with col:
            st.markdown(
                f"<div class='cp-card' style='border-top: 3px solid {accent};'>"
                f"<div class='cp-card-title' style='color:{accent};'>{title}</div>"
                f"<div style='font-size:0.82rem;color:#64748B;line-height:1.55;'>{desc}</div>"
                f"</div>",
                unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────────────────
#  PAGE: ANALYTICS (NEW)
# ─────────────────────────────────────────────────────────────────────────────
elif page == "Analytics":

    from data.analytics_data import (
        get_ca_county_coverage, get_state_comparison, get_mmr_trend,
        get_flu_weekly, get_flu_by_region, get_low_coverage_summary,
        CA_COUNTY_EXEMPTION, COUNTY_COORDS, CA_COUNTY_MMR, CA_COUNTY_DTP,
        STATE_COMPARISON
    )

    page_header(
        "Immunization Analytics",
        "County-level vaccination coverage, California vs national benchmarks, and coverage gap analysis",
        "CDC NIS 2023 · CDPH School Immunization Assessment 2023–24"
    )

    # Top-level KPIs
    k1, k2, k3, k4, k5 = st.columns(5)
    low_counties = {k: v for k, v in CA_COUNTY_MMR.items() if v < 90.0}
    ca_avg_mmr = sum(CA_COUNTY_MMR.values()) / len(CA_COUNTY_MMR)
    nat_mmr = 93.1

    for col, val, lbl, sub, variant in [
        (k1, f"{ca_avg_mmr:.1f}%", "Avg MMR (County Mean)", "Equal-weighted 58 counties", "success" if ca_avg_mmr >= 95 else "warning"),
        (k2, f"{nat_mmr}%",        "National MMR Coverage", "CDC NIS-Child 2023", "info"),
        (k3, str(len(low_counties)),"Counties Below 90%", "Below herd immunity threshold", "critical"),
        (k4, "95%",                 "Herd Immunity Target", "WHO/CDC threshold for measles", "info"),
        (k5, "58",                  "California Counties", "Assessed in 2023–24", "info"),
    ]:
        with col:
            st.markdown(stat_card(val, lbl, sub, variant), unsafe_allow_html=True)

    st.markdown("<div style='margin:20px 0;'></div>", unsafe_allow_html=True)

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "County Coverage Map",
        "CA vs National",
        "Coverage Trends",
        "Low-Coverage Analysis",
        "Flu Surveillance"
    ])

    # ── TAB 1: COUNTY MAP ────────────────────────────────────────────────────
    with tab1:
        st.markdown('<div class="cp-section-label">Select vaccine to map</div>', unsafe_allow_html=True)
        col_sel, col_info = st.columns([1, 2])
        with col_sel:
            vaccine_sel = st.selectbox("Vaccine", ["MMR (2-dose)", "DTP (4-dose)"],
                                        label_visibility="collapsed")
        with col_info:
            st.markdown(
                '<div class="cp-infobox">Showing kindergarten immunization coverage by county. '
                'The 95% threshold represents the herd immunity level needed to prevent '
                'measles transmission. Counties below 90% are at elevated outbreak risk.</div>',
                unsafe_allow_html=True)

        v_key = "MMR" if "MMR" in vaccine_sel else "DTP"
        cov_data = get_ca_county_coverage(v_key)

        # Folium ESRI map
        from data.map_builder import build_coverage_map, render_folium_map
        from data.risk_score import ACTIVE_OUTBREAKS
        outbreak_counties = set(ACTIVE_OUTBREAKS.get("measles", {}).keys())
        m = build_coverage_map(
            cov_data, CA_COUNTY_EXEMPTION,
            vaccine_label=vaccine_sel,
            highlight_outbreak=outbreak_counties)
        render_folium_map(m, height=500, key="analytics_coverage_map")

        # County table
        st.markdown('<div class="cp-section-label">All Counties — Coverage Detail</div>',
                    unsafe_allow_html=True)
        col_filter, _ = st.columns([1, 2])
        with col_filter:
            filter_opt = st.selectbox("Filter", ["All Counties", "Below 95% (below target)",
                                                   "Below 90% (high risk)"],
                                      label_visibility="collapsed")

        table_data = [(c, cov_data[c], CA_COUNTY_EXEMPTION.get(c, 0))
                      for c in sorted(cov_data.keys())]
        if "Below 95%" in filter_opt:
            table_data = [(c, v, e) for c, v, e in table_data if v < 95.0]
        elif "Below 90%" in filter_opt:
            table_data = [(c, v, e) for c, v, e in table_data if v < 90.0]

        rows_html = ""
        for county, cov, exemp in table_data:
            if cov >= 95:
                badge = '<span class="cp-badge cp-badge-green">Above target</span>'
                bar_col = "#00875A"
            elif cov >= 90:
                badge = '<span class="cp-badge cp-badge-blue">Adequate</span>'
                bar_col = "#0066CC"
            elif cov >= 85:
                badge = '<span class="cp-badge cp-badge-amber">Below target</span>'
                bar_col = "#B45309"
            else:
                badge = '<span class="cp-badge cp-badge-red">High risk</span>'
                bar_col = "#C0152A"

            rows_html += f"""
            <tr>
              <td><strong>{county}</strong></td>
              <td>
                {cov:.1f}%
                <div class="cp-coverage-bar-bg" style="width:120px;margin-top:4px;">
                  <div class="cp-coverage-bar-fill"
                       style="width:{cov:.1f}%;background:{bar_col};"></div>
                </div>
              </td>
              <td>{exemp:.1f}%</td>
              <td>{badge}</td>
            </tr>"""

        st.markdown(f"""
        <table class="cp-table">
          <thead><tr>
            <th>County</th>
            <th>{vaccine_sel} Coverage</th>
            <th>Exemption Rate</th>
            <th>Status</th>
          </tr></thead>
          <tbody>{rows_html}</tbody>
        </table>
        """, unsafe_allow_html=True)

        st.markdown('<div class="cp-disclaimer">Source: CDPH School Immunization Assessment 2023–24. '
                    'Coverage shown for kindergarten-age children. Exemption rates reflect '
                    'medical exemptions only (personal belief exemptions eliminated by SB 277, 2020).'
                    '</div>', unsafe_allow_html=True)

    # ── TAB 2: CA vs NATIONAL ────────────────────────────────────────────────
    with tab2:
        st.markdown('<div class="cp-infobox">Comparing California kindergarten and childhood '
                    'immunization coverage against national averages and Healthy People 2030 '
                    'targets. Data: CDC NIS-Child 2023.</div>', unsafe_allow_html=True)

        df_comp = get_state_comparison()

        # Grouped bar chart
        fig_comp = go.Figure()
        fig_comp.add_trace(go.Bar(
            name="California",
            x=df_comp["vaccine"], y=df_comp["california"],
            marker_color="#0066CC", text=[f"{v}%" for v in df_comp["california"]],
            textposition="outside", textfont=dict(size=10)))
        fig_comp.add_trace(go.Bar(
            name="National Average",
            x=df_comp["vaccine"], y=df_comp["national"],
            marker_color="#CBD5E1", text=[f"{v}%" for v in df_comp["national"]],
            textposition="outside", textfont=dict(size=10)))
        fig_comp.add_trace(go.Scatter(
            name="Healthy People 2030 Target",
            x=df_comp["vaccine"], y=df_comp["healthy_people_2030"],
            mode="lines+markers",
            line=dict(color="#C0152A", width=2, dash="dot"),
            marker=dict(size=6, color="#C0152A")))
        plotly_layout(fig_comp, height=380,
                      title="Immunization Coverage: California vs National vs HP2030 Target")
        fig_comp.update_layout(
            barmode="group",
            xaxis=dict(tickangle=20, tickfont=dict(size=10)),
            yaxis=dict(range=[60, 102]),
            legend=dict(orientation="h", y=1.08))
        st.plotly_chart(fig_comp, use_container_width=True)

        # Detail table
        st.markdown('<div class="cp-section-label">Coverage Detail by Vaccine</div>',
                    unsafe_allow_html=True)
        rows_html = ""
        for _, row in df_comp.iterrows():
            ca_v = row["california"]
            nat_v = row["national"]
            hp_v = row["healthy_people_2030"]
            diff = ca_v - nat_v
            diff_html = (f'<span style="color:#00875A;font-weight:700;">+{diff:.1f}%</span>'
                         if diff >= 0
                         else f'<span style="color:#C0152A;font-weight:700;">{diff:.1f}%</span>')
            hp_status = ("" if ca_v >= hp_v else
                         f'<span class="cp-badge cp-badge-red">{ca_v-hp_v:.1f}% gap</span>')
            rows_html += f"""
            <tr>
              <td><strong>{row['vaccine']}</strong></td>
              <td>{ca_v:.1f}%</td>
              <td>{nat_v:.1f}%</td>
              <td>{diff_html}</td>
              <td>{hp_v:.0f}%</td>
              <td>{hp_status if hp_status else '<span class="cp-badge cp-badge-green">On target</span>'}</td>
            </tr>"""

        st.markdown(f"""
        <table class="cp-table">
          <thead><tr>
            <th>Vaccine</th>
            <th>California</th>
            <th>National</th>
            <th>CA vs National</th>
            <th>HP2030 Target</th>
            <th>HP2030 Status</th>
          </tr></thead>
          <tbody>{rows_html}</tbody>
        </table>
        """, unsafe_allow_html=True)

        st.markdown('<div class="cp-disclaimer">Source: CDC National Immunization Survey — '
                    'Child (NIS-Child) 2023. Healthy People 2030 targets from ODPHP. '
                    'Flu coverage reflects annual influenza vaccination among children 6 months–17 years.'
                    '</div>', unsafe_allow_html=True)

    # ── TAB 3: TRENDS ────────────────────────────────────────────────────────
    with tab3:
        st.markdown('<div class="cp-infobox">California kindergarten MMR 2-dose coverage '
                    'over the past decade. The post-COVID dip (2020–2021) reflects disrupted '
                    'well-child visits and school closures. Coverage has largely recovered '
                    'but remains uneven across counties.</div>', unsafe_allow_html=True)

        df_trend = get_mmr_trend()
        fig_trend = go.Figure()
        fig_trend.add_trace(go.Scatter(
            x=df_trend["year"], y=df_trend["ca_mmr"],
            name="California MMR", mode="lines+markers",
            line=dict(color="#0066CC", width=2.5),
            marker=dict(size=7, color="#0066CC"),
            fill="tonexty", fillcolor="rgba(0,102,204,0.05)"))
        fig_trend.add_trace(go.Scatter(
            x=df_trend["year"], y=df_trend["national_mmr"],
            name="National Average", mode="lines+markers",
            line=dict(color="#94A3B8", width=2, dash="dot"),
            marker=dict(size=5, color="#94A3B8")))
        fig_trend.add_trace(go.Scatter(
            x=df_trend["year"], y=df_trend["herd_immunity"],
            name="Herd Immunity Threshold (95%)",
            mode="lines",
            line=dict(color="#C0152A", width=1.5, dash="dash"),
            opacity=0.7))
        fig_trend.add_vrect(x0=2020, x1=2021, fillcolor="rgba(180,83,9,0.07)",
                             line_width=0, annotation_text="COVID disruption",
                             annotation_position="top left",
                             annotation_font_size=10, annotation_font_color="#B45309")
        plotly_layout(fig_trend, height=360,
                      title="CA vs National MMR Coverage Trend (2014–2024)")
        fig_trend.update_layout(
            xaxis=dict(dtick=1, tickangle=0),
            yaxis=dict(range=[88, 100]),
            legend=dict(orientation="h", y=1.1))
        st.plotly_chart(fig_trend, use_container_width=True)

        # Year-over-year change table
        st.markdown('<div class="cp-section-label">Year-over-Year Change</div>',
                    unsafe_allow_html=True)
        rows_html = ""
        years = df_trend["year"].tolist()
        ca_vals = df_trend["ca_mmr"].tolist()
        nat_vals = df_trend["national_mmr"].tolist()
        for i in range(1, len(years)):
            ca_chg = ca_vals[i] - ca_vals[i-1]
            nat_chg = nat_vals[i] - nat_vals[i-1]
            ca_html = (f'<span style="color:#00875A;">+{ca_chg:.1f}%</span>'
                       if ca_chg > 0 else f'<span style="color:#C0152A;">{ca_chg:.1f}%</span>')
            nat_html = (f'<span style="color:#00875A;">+{nat_chg:.1f}%</span>'
                        if nat_chg > 0 else f'<span style="color:#C0152A;">{nat_chg:.1f}%</span>')
            status = ("Above threshold" if ca_vals[i] >= 95
                      else "Below threshold")
            badge = (f'<span class="cp-badge cp-badge-green">{status}</span>'
                     if ca_vals[i] >= 95
                     else f'<span class="cp-badge cp-badge-red">{status}</span>')
            rows_html += f"""
            <tr>
              <td>{years[i]}</td>
              <td>{ca_vals[i]:.1f}%</td>
              <td>{ca_html}</td>
              <td>{nat_vals[i]:.1f}%</td>
              <td>{nat_html}</td>
              <td>{badge}</td>
            </tr>"""

        st.markdown(f"""
        <table class="cp-table">
          <thead><tr>
            <th>Year</th>
            <th>CA MMR</th>
            <th>CA Change</th>
            <th>National MMR</th>
            <th>National Change</th>
            <th>CA Threshold Status</th>
          </tr></thead>
          <tbody>{rows_html}</tbody>
        </table>
        """, unsafe_allow_html=True)

    # ── TAB 4: LOW COVERAGE ANALYSIS ─────────────────────────────────────────
    with tab4:
        df_low = get_low_coverage_summary()

        st.markdown(
            f'<div class="cp-infobox critical">'
            f'<strong>{len(df_low)} counties</strong> are below the 90% MMR coverage threshold. '
            f'These communities are at elevated risk of measles outbreak. '
            f'The 95% herd immunity threshold requires coordinated catch-up campaigns.</div>',
            unsafe_allow_html=True)

        c_chart, c_table = st.columns([1.4, 1])

        with c_chart:
            fig_low = go.Figure()
            bar_colors = ["#C0152A" if v < 85 else "#B45309"
                          for v in df_low["mmr_coverage"].tolist()]
            fig_low.add_trace(go.Bar(
                y=df_low["county"].tolist(),
                x=df_low["mmr_coverage"].tolist(),
                orientation="h",
                marker_color=bar_colors,
                text=[f"{v:.1f}%" for v in df_low["mmr_coverage"]],
                textposition="outside",
                textfont=dict(size=9)))
            fig_low.add_vline(x=95, line_dash="dash", line_color="#0066CC",
                               annotation_text="Herd immunity 95%",
                               annotation_font_size=9,
                               annotation_font_color="#0066CC")
            fig_low.add_vline(x=90, line_dash="dot", line_color="#C0152A",
                               annotation_text="Risk threshold 90%",
                               annotation_font_size=9,
                               annotation_font_color="#C0152A",
                               annotation_position="bottom right")
            plotly_layout(fig_low, height=max(280, len(df_low) * 22),
                          title="Counties Below 90% MMR Coverage")
            fig_low.update_layout(
                xaxis=dict(range=[76, 97]),
                yaxis=dict(autorange="reversed"))
            st.plotly_chart(fig_low, use_container_width=True)

        with c_table:
            st.markdown('<div class="cp-section-label">Coverage Gap Summary</div>',
                        unsafe_allow_html=True)
            rows_html = ""
            for _, row in df_low.iterrows():
                cov = row["mmr_coverage"]
                gap = row["gap_to_herd_immunity"]
                exemp = row["exemption_rate"]
                risk_col = "#C0152A" if cov < 85 else "#B45309"
                rows_html += f"""
                <tr>
                  <td><strong>{row['county']}</strong></td>
                  <td style="color:{risk_col};font-weight:700;">{cov:.1f}%</td>
                  <td style="color:#C0152A;">{gap:.1f}%</td>
                  <td>{exemp:.1f}%</td>
                </tr>"""

            st.markdown(f"""
            <table class="cp-table">
              <thead><tr>
                <th>County</th>
                <th>MMR Coverage</th>
                <th>Gap to 95%</th>
                <th>Exemption Rate</th>
              </tr></thead>
              <tbody>{rows_html}</tbody>
            </table>
            """, unsafe_allow_html=True)

        # Exemption vs coverage scatter
        st.markdown('<div class="cp-section-label" style="margin-top:24px;">'
                    'Exemption Rate vs MMR Coverage — All Counties</div>',
                    unsafe_allow_html=True)
        all_counties = list(CA_COUNTY_MMR.keys())
        all_mmr = [CA_COUNTY_MMR[c] for c in all_counties]
        all_exemp = [CA_COUNTY_EXEMPTION.get(c, 0) for c in all_counties]
        dot_col = ["#C0152A" if v < 90 else "#0066CC" if v < 95 else "#00875A"
                   for v in all_mmr]

        fig_scatter = go.Figure(go.Scatter(
            x=all_exemp, y=all_mmr, mode="markers",
            marker=dict(size=9, color=dot_col, opacity=0.75,
                        line=dict(width=1, color="rgba(255,255,255,0.8)")),
            text=[f"<b>{c}</b><br>MMR: {m:.1f}%<br>Exemptions: {e:.1f}%"
                  for c, m, e in zip(all_counties, all_mmr, all_exemp)],
            hovertemplate="%{text}<extra></extra>"))
        fig_scatter.add_hline(y=95, line_dash="dash", line_color="#0066CC",
                               annotation_text="95% herd immunity",
                               annotation_font_size=9)
        fig_scatter.add_hline(y=90, line_dash="dot", line_color="#C0152A",
                               annotation_text="90% risk threshold",
                               annotation_font_size=9)
        plotly_layout(fig_scatter, height=320,
                      title="Relationship: Medical Exemption Rate vs MMR Coverage")
        fig_scatter.update_layout(
            xaxis=dict(title=dict(text="Medical Exemption Rate (%)", font=dict(size=11))),
            yaxis=dict(title=dict(text="MMR Coverage (%)", font=dict(size=11)),
                       range=[78, 100]))
        st.plotly_chart(fig_scatter, use_container_width=True)
        st.caption("Higher exemption rates are associated with lower vaccination coverage. "
                   "Source: CDPH School Immunization Assessment 2023–24.")

    # ── TAB 5: FLU SURVEILLANCE ───────────────────────────────────────────────
    with tab5:
        df_flu = get_flu_weekly()
        df_region = get_flu_by_region()

        f1, f2 = st.columns([1.6, 1])

        with f1:
            fig_flu = go.Figure()
            fig_flu.add_trace(go.Scatter(
                x=df_flu["week"], y=df_flu["positivity"],
                name="California", mode="lines+markers",
                line=dict(color="#B45309", width=2.5),
                fill="tozeroy", fillcolor="rgba(180,83,9,0.07)",
                marker=dict(size=5, color="#B45309")))
            fig_flu.add_trace(go.Scatter(
                x=df_flu["week"], y=df_flu["national_positivity"],
                name="National Average", mode="lines",
                line=dict(color="#CBD5E1", width=2, dash="dot")))
            fig_flu.add_hline(y=10, line_dash="dot", line_color="#94A3B8",
                               annotation_text="Elevated threshold (10%)",
                               annotation_font_size=9, annotation_font_color="#94A3B8")
            plotly_layout(fig_flu, height=340,
                          title="CA vs National Flu Test Positivity — 2024–25 Season")
            fig_flu.update_layout(
                xaxis=dict(tickangle=45, tickfont=dict(size=9)),
                legend=dict(orientation="h", y=1.1))
            st.plotly_chart(fig_flu, use_container_width=True)

        with f2:
            st.markdown('<div class="cp-section-label">Coverage by CA Region</div>',
                        unsafe_allow_html=True)
            rows_html = ""
            for _, row in df_region.sort_values("coverage_pct", ascending=False).iterrows():
                cov = row["coverage_pct"]
                bar_col = "#0066CC" if cov >= 55 else "#B45309" if cov >= 45 else "#C0152A"
                rows_html += f"""
                <tr>
                  <td><strong>{row['region']}</strong></td>
                  <td>
                    {cov:.1f}%
                    <div class="cp-coverage-bar-bg" style="width:90px;margin-top:3px;">
                      <div class="cp-coverage-bar-fill"
                           style="width:{cov:.0f}%;background:{bar_col};"></div>
                    </div>
                  </td>
                </tr>"""

            st.markdown(f"""
            <table class="cp-table">
              <thead><tr>
                <th>Region</th>
                <th>Flu Vaccination Coverage</th>
              </tr></thead>
              <tbody>{rows_html}</tbody>
            </table>
            """, unsafe_allow_html=True)

            st.markdown('<div class="cp-disclaimer" style="margin-top:12px;">'
                        'Flu coverage from CDC NIS-Flu 2023–24. '
                        'HP2030 target: 70%.</div>',
                        unsafe_allow_html=True)

        # National flu context
        st.markdown('<div class="cp-section-label" style="margin-top:20px;">'
                    'National Flu Season Severity Context</div>', unsafe_allow_html=True)
        seasons = ["2018-19","2019-20","2020-21","2021-22","2022-23","2023-24","2024-25*"]
        severity = [3.1, 2.8, 0.4, 3.8, 2.9, 4.1, 4.6]
        colors_s = ["#CBD5E1","#CBD5E1","#CBD5E1","#CBD5E1","#CBD5E1","#0066CC","#C0152A"]
        fig_sev = go.Figure(go.Bar(
            x=seasons, y=severity, marker_color=colors_s,
            text=[f"{v}x" for v in severity], textposition="outside",
            textfont=dict(size=10)))
        plotly_layout(fig_sev, height=280,
                      title="US Flu Season Severity Index (relative to 2017-18 baseline)")
        fig_sev.update_layout(yaxis=dict(range=[0,5.5]))
        st.plotly_chart(fig_sev, use_container_width=True)
        st.caption("2024-25 is the third most severe season since 2010. "
                   "*2024-25 data through March 2026. Source: CDC FluView.")


# ─────────────────────────────────────────────────────────────────────────────
#  PAGE: VACCINE HUB
# ─────────────────────────────────────────────────────────────────────────────
elif page == "Vaccine Hub":
    from data.vaccine_hub_data import (
        VACCINES_EN, GROUP_META, get_group, get_age_labels, get_by_age
    )

    page_header("Vaccine Hub",
                "Complete CDPH immunization schedules — from birth through seniors",
                "CDPH · ACIP · CDC · Updated March 2026")

    # ── Helper: render one vaccine card ──────────────────────────────────────
    def render_vaccine_card(v, color, grp, age):
        req_badge = ('<span class="cp-badge cp-badge-red" style="font-size:0.65rem;">'
                     'CA Required</span>' if v.get("ca_required") else "")

        note_html = (
            f'<div style="background:#FFFBEB;border-left:3px solid #B45309;'
            f'border-radius:0 4px 4px 0;padding:8px 12px;margin-top:10px;'
            f'font-size:0.78rem;color:#78350F;line-height:1.5;">'
            f'<strong>Note:</strong> {v["note"]}</div>'
            if v.get("note") else "")

        st.markdown(
            f"<div class='cp-card' style='border-left:4px solid {color};"
            f"margin-bottom:0;'>"
            f"<div style='display:flex;justify-content:space-between;"
            f"align-items:flex-start;margin-bottom:4px;'>"
            f"<div style='font-size:0.95rem;font-weight:800;color:#0A2540;"
            f"line-height:1.3;flex:1;'>{v['name']}</div>"
            f"{req_badge}</div>"
            f"<div style='font-size:0.78rem;color:#64748B;margin-bottom:8px;"
            f"font-style:italic;'>{v['disease']}</div>"
            f"<div style='display:flex;gap:6px;flex-wrap:wrap;margin-bottom:10px;'>"
            f"<span class='cp-badge cp-badge-green' style='font-size:0.68rem;'>"
            f"{v['effectiveness']}</span>"
            f"<span class='cp-badge cp-badge-gray' style='font-size:0.68rem;'>"
            f"{v['doses']}</span></div>"
            f"<div class='irow'><span class='irow-l'>When</span>"
            f"<span class='irow-v'>{v['timing']}</span></div>"
            f"{note_html}</div>",
            unsafe_allow_html=True)

        # Unique session state key per vaccine
        safe = (grp + "_" + age + "_" + v['name'])
        safe = "".join(c if c.isalnum() else "_" for c in safe)[:80]
        key = f"vhub_{safe}"
        if key not in st.session_state:
            st.session_state[key] = False

        if st.button("Why this vaccine matters", key=f"btn_{safe}",
                     use_container_width=True):
            st.session_state[key] = not st.session_state[key]

        if st.session_state[key]:
            st.markdown(
                f"<div style='background:#F0F7FF;border:1px solid #BFDBFE;"
                f"border-radius:6px;padding:14px 16px;margin-top:-8px;"
                f"font-size:0.88rem;color:#1E3A5F;line-height:1.7;'>"
                f"{v['why']}</div>",
                unsafe_allow_html=True)
            st.link_button("CDPH Guidance", v["url"], use_container_width=True)

    # ── Group tabs ────────────────────────────────────────────────────────────
    tab_labels = ["Babies & Infants", "Children", "Preteens & Teens",
                  "Pregnancy", "Adults", "Seniors 65+"]
    group_keys = ["babies", "children", "preteens", "pregnant", "adults", "seniors"]

    tabs = st.tabs(tab_labels)

    for tab, group_key in zip(tabs, group_keys):
        meta = GROUP_META[group_key]
        color = meta["color"]

        with tab:
            # Group header
            st.markdown(
                f"<div style='background:linear-gradient(135deg,#0A2540,{color});"
                f"border-radius:8px;padding:16px 24px;margin-bottom:20px;"
                f"display:flex;align-items:center;justify-content:space-between;'>"
                f"<div>"
                f"<div style='font-size:1.1rem;font-weight:800;color:#fff;"
                f"font-family:Inter Tight,sans-serif;'>{meta['label']}</div>"
                f"<div style='font-size:0.78rem;color:#94A3B8;margin-top:2px;'>"
                f"{meta['subtitle']}</div></div>"
                f"<a href='{meta['cdph_url']}' target='_blank' "
                f"style='font-size:0.72rem;font-weight:700;color:#60A5FA;"
                f"text-decoration:none;border:1px solid rgba(255,255,255,0.2);"
                f"padding:5px 12px;border-radius:4px;background:rgba(255,255,255,0.08);'>"
                f"View CDPH Page</a></div>",
                unsafe_allow_html=True)

            # Pregnancy warning
            if group_key == "pregnant":
                st.markdown(
                    '<div class="cp-infobox warning">Always consult your OB/GYN or '
                    'midwife before making vaccination decisions during pregnancy. '
                    'Live vaccines (MMR, Varicella) cannot be given during pregnancy.'
                    '</div>', unsafe_allow_html=True)

            # Age-label sub-sections
            age_labels = get_age_labels(group_key)

            for age_label in age_labels:
                vaccines_in_age = get_by_age(group_key, age_label)

                # Age label header
                st.markdown(
                    f"<div style='background:{color}18;border-left:4px solid {color};"
                    f"border-radius:0 6px 6px 0;padding:8px 16px;margin:18px 0 12px;"
                    f"font-size:0.82rem;font-weight:700;color:{color};"
                    f"text-transform:uppercase;letter-spacing:0.05em;'>"
                    f"{age_label} "
                    f"<span style='font-size:0.72rem;font-weight:500;color:#94A3B8;"
                    f"text-transform:none;letter-spacing:0;'>"
                    f"({len(vaccines_in_age)} vaccine{'s' if len(vaccines_in_age)!=1 else ''})"
                    f"</span></div>",
                    unsafe_allow_html=True)

                # Cards — 2 per row
                for i in range(0, len(vaccines_in_age), 2):
                    row_v = vaccines_in_age[i:i+2]
                    cols = st.columns(2)
                    for j, v in enumerate(row_v):
                        with cols[j]:
                            render_vaccine_card(v, color, group_key, age_label)

            # Footer note
            st.markdown(
                f'<div class="cp-disclaimer" style="margin-top:24px;">'
                f'Source: <a href="{meta["cdph_url"]}" target="_blank" '
                f'style="color:#0066CC;">CDPH {meta["label"]} Immunization Page</a>. '
                f'Always consult your healthcare provider for personalized vaccine recommendations. '
                f'Schedule vaccines at '
                f'<a href="https://myturn.ca.gov" target="_blank" style="color:#0066CC;">'
                f'MyTurn.ca.gov</a>.</div>',
                unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────────────────
#  PAGE: DISEASE LIBRARY
# ─────────────────────────────────────────────────────────────────────────────
elif page == "Disease Library":
    try:
        from data.diseases import DISEASES, CATEGORIES, get_disease
    except ImportError:
        st.error("Disease data module not found. Ensure data/diseases.py exists.")
        st.stop()

    page_header("Disease Library",
                "In-depth guides for communicable diseases — symptoms, transmission, "
                "prevention, treatment, and current California situation",
                "CDC · CDPH")

    sc, fc = st.columns([2, 1])
    with sc:
        search = st.text_input("Search diseases", placeholder="e.g. measles, flu, RSV...",
                                label_visibility="collapsed")
    with fc:
        selected_cat = st.selectbox("Category", ["All Categories"] + CATEGORIES,
                                     label_visibility="collapsed")

    filtered = DISEASES
    if selected_cat != "All Categories":
        filtered = [d for d in filtered if d["category"] == selected_cat]
    if search:
        s = search.lower()
        filtered = [d for d in filtered
                    if s in d["name"].lower() or s in d["category"].lower()
                    or s in d["scientific_name"].lower()]

    if "selected_disease" not in st.session_state:
        st.session_state.selected_disease = None

    def list_item(text, color="#334155", icon="▸", border="#F1F5F9"):
        st.markdown(
            f"<div style='padding:7px 0 7px 18px;border-bottom:1px solid {border};"
            f"font-size:0.88rem;color:{color};position:relative;line-height:1.5;'>"
            f"<span style='position:absolute;left:2px;'>{icon}</span>{text}</div>",
            unsafe_allow_html=True)

    if st.session_state.selected_disease:
        d = get_disease(st.session_state.selected_disease)
        if d:
            if st.button("Back to Disease Library"):
                st.session_state.selected_disease = None
                st.rerun()
            st.divider()
            dcolor = d["color"]

            vax_txt = "Vaccine Available" if d["vaccine_available"] else "No Vaccine"
            vax_variant = "cp-badge-green" if d["vaccine_available"] else "cp-badge-red"
            rep_html = ('<span class="cp-badge cp-badge-amber">CA Reportable</span>'
                        if d["reportable_ca"] else "")

            st.markdown(
                f"<div style='background:linear-gradient(135deg,#0A2540,{dcolor});"
                f"border-radius:10px;padding:28px 36px;margin-bottom:22px;color:#fff;'>"
                f"<div style='font-size:1.7rem;font-weight:800;letter-spacing:-0.02em;"
                f"margin-bottom:4px;font-family:Inter Tight,sans-serif;'>{d['name']}</div>"
                f"<div style='font-size:0.88rem;color:#94A3B8;margin-bottom:12px;'>"
                f"{d['scientific_name']} · {d['category']}</div>"
                f"<span class='cp-badge {vax_variant}'>{vax_txt}</span>{rep_html}</div>",
                unsafe_allow_html=True)

            glance_items = list(d["at_a_glance"].items())
            gcols = st.columns(len(glance_items))
            for col, (label, value) in zip(gcols, glance_items):
                with col:
                    st.markdown(
                        f"<div class='cp-stat-card info'>"
                        f"<div style='font-size:0.7rem;font-weight:700;color:#94A3B8;"
                        f"text-transform:uppercase;letter-spacing:0.06em;"
                        f"margin-bottom:5px;'>{label}</div>"
                        f"<div style='font-size:0.88rem;color:#0A2540;font-weight:600;"
                        f"line-height:1.4;'>{value}</div></div>",
                        unsafe_allow_html=True)

            st.markdown("<div style='margin-top:16px;'></div>", unsafe_allow_html=True)

            tab_labels = ["Current Situation", "Overview", "Symptoms",
                          "Transmission", "Prevention & Treatment"]
            if "immunization" in d:
                tab_labels.append("Immunization")
            if "clinical_guidance" in d:
                tab_labels.append("Clinical Guidance")
            tabs = st.tabs(tab_labels)

            with tabs[0]:
                c1, c2 = st.columns(2)
                with c1:
                    st.markdown("**National Situation**")
                    st.write(d["current_situation"])
                with c2:
                    st.markdown("**California Situation**")
                    st.write(d["ca_situation"])
                if d.get("case_data"):
                    cd = d["case_data"]
                    if cd["type"] == "bar":
                        fig = go.Figure(go.Bar(
                            x=cd["x"], y=cd["y"], marker_color=dcolor,
                            text=cd["y"], textposition="outside"))
                    elif cd["type"] == "line":
                        fig = go.Figure(go.Scatter(
                            x=cd["x"], y=cd["y"], mode="lines+markers",
                            line=dict(color=dcolor, width=2.5),
                            fill="tozeroy", fillcolor=f"rgba(100,100,200,0.06)"))
                    else:
                        fig = None
                    if fig:
                        plotly_layout(fig, height=300, title=cd.get("title"))
                        st.plotly_chart(fig, use_container_width=True)
                lc1, lc2, lc3 = st.columns(3)
                with lc1: st.link_button("CDC Information", d["cdc_link"])
                with lc2: st.link_button("CDPH Guidance", d["cdph_link"])
                with lc3: st.link_button("CA Reporting", d["ca_reporting_link"])

            with tabs[1]:
                st.write(d["overview"])
                st.markdown("**Who is at Highest Risk?**")
                for g in d["high_risk_groups"]:
                    list_item(g)

            with tabs[2]:
                s1, s2 = st.columns(2)
                with s1:
                    st.markdown("**Common Symptoms**")
                    for s in d["symptoms_common"]:
                        list_item(s)
                with s2:
                    st.markdown("**Severe — Seek Immediate Care**")
                    for s in d["symptoms_severe"]:
                        list_item(s, color="#991B1B", border="#FEE2E2")
                st.markdown(f'<div class="cp-infobox critical">'
                            f'When to seek care: {d["when_to_seek_care"]}</div>',
                            unsafe_allow_html=True)

            with tabs[3]:
                st.write(d["transmission_detail"])
                for route in d["transmission_routes"]:
                    list_item(route)

            with tabs[4]:
                pc, tc = st.columns(2)
                with pc:
                    st.markdown("**Prevention**")
                    for p in d["prevention"]:
                        list_item(p, color="#065F46", border="#D1FAE5")
                with tc:
                    st.markdown("**Treatment**")
                    for t in d["treatment"]:
                        list_item(t)
                if d.get("treatment_note"):
                    st.markdown(f'<div class="cp-infobox">{d["treatment_note"]}</div>',
                                unsafe_allow_html=True)

            if "Immunization" in tab_labels:
                imm_idx = tab_labels.index("Immunization")
                with tabs[imm_idx]:
                    imm = d["immunization"]
                    if imm.get("schedules"):
                        for sched in imm["schedules"]:
                            sc_col = sched["color"]
                            st.markdown(
                                f"<div class='cp-card' style='border-left:4px solid {sc_col};'>"
                                f"<div class='cp-card-title'>{sched['group']}</div>"
                                f"<div style='display:flex;gap:10px;flex-wrap:wrap;margin:8px 0;'>"
                                f"<span class='cp-badge cp-badge-gray'>{sched['doses']}</span>"
                                f"<span class='cp-badge cp-badge-green'>"
                                f"{sched['effectiveness']}</span>"
                                f"<span class='cp-badge cp-badge-blue'>"
                                f"{sched['schedule']}</span></div>"
                                f"<div style='font-size:0.83rem;color:#475569;"
                                f"line-height:1.5;'>{sched['notes']}</div></div>",
                                unsafe_allow_html=True)
                    if imm.get("post_exposure"):
                        st.markdown(f'<div class="cp-infobox critical">'
                                    f'Post-Exposure: {imm["post_exposure"]}</div>',
                                    unsafe_allow_html=True)
                    st.link_button("CDPH Immunization Guidance", d["cdph_link"])

            # Clinical Guidance tab — renders for any disease with clinical_guidance field
            if "Clinical Guidance" in tab_labels:
                cg_idx = tab_labels.index("Clinical Guidance")
                with tabs[cg_idx]:
                    cg = d["clinical_guidance"]
                    dcolor = d["color"]

                    st.markdown(
                        '<div class="cp-infobox warning">'
                        'This tab provides structured clinical reference guidance based on '
                        'CDC, CDPH, and WHO protocols. Always contact your local health '
                        'department for reportable diseases and consult an infectious disease '
                        'specialist for clinical management decisions.'
                        '</div>', unsafe_allow_html=True)

                    # Reporting + isolation header
                    st.markdown(
                        f"<div style='display:flex;gap:10px;flex-wrap:wrap;margin:12px 0;'>"
                        f"<span class='cp-badge cp-badge-red'>Report within: {cg.get('report_within','')}</span>"
                        f"<span class='cp-badge cp-badge-gray'>ICD-10: {cg.get('icd10','')}</span>"
                        f"</div>", unsafe_allow_html=True)

                    if cg.get("isolation"):
                        st.markdown(
                            f'<div class="cp-infobox critical">'
                            f'<strong>Isolation:</strong> {cg["isolation"]}</div>',
                            unsafe_allow_html=True)

                    cg_tab1, cg_tab2, cg_tab3, cg_tab4 = st.tabs([
                        "Infection Control", "PEP Options",
                        "Treatment Protocol", "Investigation Checklist"
                    ])

                    with cg_tab1:
                        st.markdown("**Infection Control Measures**")
                        for step in cg.get("infection_control", []):
                            is_critical = any(kw in step.lower() for kw in
                                ["immediately","full","isolat","negative pressure",
                                 "n95","bsl","call","notify","do not"])
                            col = "#991B1B" if is_critical else "#334155"
                            border = "#FEE2E2" if is_critical else "#F1F5F9"
                            st.markdown(
                                f"<div style='padding:6px 0 6px 16px;"
                                f"border-bottom:1px solid {border};"
                                f"font-size:0.86rem;color:{col};position:relative;'>"
                                f"<span style='position:absolute;left:2px;"
                                f"color:{dcolor};'>▸</span>{step}</div>",
                                unsafe_allow_html=True)

                    with cg_tab2:
                        pep = cg.get("pep", {})
                        if pep.get("window"):
                            st.markdown(
                                f'<div class="cp-infobox">'
                                f'<strong>PEP Window:</strong> {pep["window"]}</div>',
                                unsafe_allow_html=True)
                        for option in pep.get("options", []):
                            st.markdown(
                                f"<div class='cp-card' style='border-left:4px solid {dcolor};'>"
                                f"<div class='cp-card-title'>{option['agent']}</div>"
                                f"<span class='cp-badge cp-badge-blue'>{option['population']}</span>"
                                f"<div class='irow' style='margin-top:8px;'>"
                                f"<span class='irow-l'>Dose</span>"
                                f"<span class='irow-v'>{option['dose']}</span></div>"
                                f"<div class='irow'><span class='irow-l'>Timing</span>"
                                f"<span class='irow-v'>{option['timing']}</span></div>"
                                f"<div class='irow'><span class='irow-l'>Notes</span>"
                                f"<span class='irow-v'>{option['notes']}</span></div>"
                                f"</div>", unsafe_allow_html=True)

                    with cg_tab3:
                        st.markdown("**Treatment Protocol**")
                        for step in cg.get("treatment_clinical", []):
                            is_bold = not step.startswith("  ")
                            style = ("font-weight:600;color:#0A2540;"
                                     if is_bold else "color:#475569;font-size:0.83rem;padding-left:12px;")
                            border = "#F1F5F9" if is_bold else "#F8FAFC"
                            arrow = (f'<span style="position:absolute;left:2px;color:{dcolor};">▸</span>'
                                     if is_bold else '')
                            st.markdown(
                                f"<div style='padding:5px 0 5px 14px;"
                                f"border-bottom:1px solid {border};"
                                f"font-size:0.85rem;{style}position:relative;'>"
                                f"{arrow}{step.strip()}</div>",
                                unsafe_allow_html=True)

                    with cg_tab4:
                        checklist = cg.get("checklist", [])
                        checklist_key = f"checklist_{d['id']}"
                        if checklist_key not in st.session_state:
                            st.session_state[checklist_key] = {}

                        completed = sum(1 for item, _, _ in checklist
                                        if st.session_state[checklist_key].get(item, False))
                        pct = (completed / len(checklist) * 100) if checklist else 0
                        bar_col = ("#00875A" if pct == 100
                                   else "#0066CC" if pct >= 50 else "#B45309")
                        st.markdown(
                            f"<div style='display:flex;align-items:center;gap:12px;margin:8px 0 16px;'>"
                            f"<div style='flex:1;'><div class='cp-coverage-bar-bg' style='height:8px;'>"
                            f"<div class='cp-coverage-bar-fill' style='width:{pct:.0f}%;"
                            f"background:{bar_col};height:8px;'></div></div></div>"
                            f"<span style='font-size:0.82rem;font-weight:700;color:{bar_col};'>"
                            f"{completed}/{len(checklist)} completed</span></div>",
                            unsafe_allow_html=True)

                        priority_colors = {
                            "critical": "#C0152A", "high": "#B45309", "medium": "#0066CC"
                        }
                        for item, timing, priority in checklist:
                            pcol = priority_colors.get(priority, "#475569")
                            checked = st.session_state[checklist_key].get(item, False)
                            col1, col2 = st.columns([3, 1])
                            with col1:
                                new_val = st.checkbox(item, value=checked,
                                                       key=f"chk_{d['id']}_{item[:30]}")
                                st.session_state[checklist_key][item] = new_val
                            with col2:
                                st.markdown(
                                    f"<div style='padding-top:4px;'>"
                                    f"<span class='cp-badge' style='background:{pcol}15;"
                                    f"color:{pcol};border:1px solid {pcol}30;'>"
                                    f"{priority.upper()}</span><br>"
                                    f"<span style='font-size:0.72rem;color:#94A3B8;'>"
                                    f"{timing}</span></div>",
                                    unsafe_allow_html=True)

                        c_btn1, c_btn2 = st.columns(2)
                        with c_btn1:
                            if st.button("Reset checklist", key=f"reset_cg_{d['id']}"):
                                st.session_state[checklist_key] = {}
                                st.rerun()
                        with c_btn2:
                            lines = [f"{d['name']} Investigation Checklist\n"]
                            for item, timing, priority in checklist:
                                done = "☑" if st.session_state[checklist_key].get(item, False) else "☐"
                                lines.append(f"{done} [{priority.upper()}] {item} — {timing}")
                            st.download_button(
                                "Export Checklist (.txt)",
                                data="\n".join(lines),
                                file_name=f"{d['id']}_checklist.txt",
                                mime="text/plain")

    else:
        st.caption(f"Showing {len(filtered)} diseases")
        for i in range(0, len(filtered), 3):
            row = filtered[i:i+3]
            cols = st.columns(3)
            for j, disease in enumerate(row):
                with cols[j]:
                    dcolor = disease["color"]
                    vax_html = (
                        '<span class="cp-badge cp-badge-green">Vaccine available</span>'
                        if disease["vaccine_available"]
                        else '<span class="cp-badge cp-badge-red">No vaccine</span>')
                    rep_html = (
                        '<span class="cp-badge cp-badge-amber">CA Reportable</span>'
                        if disease["reportable_ca"] else "")
                    st.markdown(
                        f"<div class='cp-card' style='border-top:3px solid {dcolor};'>"
                        f"<div style='font-size:1.05rem;font-weight:800;"
                        f"color:#0A2540;margin-bottom:2px;'>{disease['name']}</div>"
                        f"<div style='font-size:0.74rem;color:#94A3B8;margin-bottom:8px;"
                        f"font-style:italic;'>{disease['scientific_name']}</div>"
                        f"<div style='font-size:0.74rem;font-weight:600;color:{dcolor};"
                        f"text-transform:uppercase;letter-spacing:0.05em;"
                        f"margin-bottom:8px;'>{disease['category']}</div>"
                        f"<div style='font-size:0.82rem;color:#334155;"
                        f"background:#F7F9FC;border-radius:6px;padding:7px 10px;"
                        f"margin-bottom:10px;'>{disease['hero_stat']}</div>"
                        f"<div>{vax_html}{rep_html}</div></div>",
                        unsafe_allow_html=True)
                    if st.button(f"View {disease['name']}",
                                 key=f"dis_{disease['id']}", use_container_width=True):
                        st.session_state.selected_disease = disease["id"]
                        st.rerun()


# ─────────────────────────────────────────────────────────────────────────────
#  PAGE: VACCINE SAFETY INTELLIGENCE
# ─────────────────────────────────────────────────────────────────────────────
elif page == "Vaccine Safety":
    from pages_extra import render_vaccine_safety
    render_vaccine_safety(page_header, stat_card, plotly_layout)


# ─────────────────────────────────────────────────────────────────────────────
#  PAGE: SCHOOL IMMUNIZATION COMPLIANCE
# ─────────────────────────────────────────────────────────────────────────────
elif page == "School Compliance":
    from pages_extra import render_school_compliance
    render_school_compliance(page_header, stat_card, plotly_layout, coverage_bar)


elif page == "AI Health Advisor":
    try:
        from data.vax_agent import run_agent
    except ImportError:
        st.error("AI agent module not found. Ensure data/vax_agent.py exists.")
        st.stop()

    page_header("AI Health Advisor",
                "LangChain agent — searches CDPH/CDC guidelines, checks outbreak status, "
                "calculates vaccine schedules, and finds providers",
                "Powered by Groq LLM · LangChain")

    with st.expander("How does this agent work?"):
        st.markdown(
            '<div class="cp-infobox">This is a true reasoning agent, not a chatbot. '
            'It <strong>calls tools autonomously</strong> — searching guidelines, '
            'checking outbreak data, calculating vaccine schedules, and finding providers — '
            'before synthesizing a grounded, personalized response. '
            'Every answer cites CDPH/CDC guidelines.</div>',
            unsafe_allow_html=True)
        cols = st.columns(5)
        for col, (name, desc) in zip(cols, [
            ("CDPH/CDC Guidelines", "Searches knowledge base"),
            ("Outbreak Status", "Checks disease activity"),
            ("Vaccine Schedule", "Calculates by age"),
            ("Provider Finder", "VFC clinics near you"),
            ("VFC Eligibility", "Free vaccine check"),
        ]):
            with col:
                st.markdown(
                    f"<div class='cp-stat-card info' style='text-align:center;"
                    f"padding:12px;'>"
                    f"<div style='font-size:0.82rem;font-weight:700;"
                    f"color:#0A2540;'>{name}</div>"
                    f"<div style='font-size:0.74rem;color:#94A3B8;"
                    f"margin-top:3px;'>{desc}</div></div>",
                    unsafe_allow_html=True)

    example_qs = [
        "I'm 32 weeks pregnant in Hollister. What vaccines do I need?",
        "My baby is 6 months old and uninsured. Are they eligible for free vaccines?",
        "What vaccines does my 11-year-old need before 7th grade in California?",
        "My child was exposed to whooping cough at school. What should I do?",
        "I'm 65 and never had shingles vaccine. Where can I get it in Sacramento?",
        "Is measles still a concern? Should I check my kids' records?",
    ]
    eq_cols = st.columns(3)
    for idx, q in enumerate(example_qs):
        with eq_cols[idx % 3]:
            short = q[:52] + "..." if len(q) > 52 else q
            if st.button(short, key=f"eq_{idx}", use_container_width=True):
                st.session_state.agent_question = q

    user_q = st.chat_input("Ask anything about vaccines, diseases, schedules, or providers...")
    question = None
    if user_q:
        question = user_q
    elif st.session_state.get("agent_question"):
        question = st.session_state.agent_question
        st.session_state.agent_question = None

    if "agent_history" not in st.session_state:
        st.session_state.agent_history = []

    if question:
        st.session_state.agent_history.append({"role": "user", "content": question})
        with st.spinner("Searching guidelines and reasoning through your question..."):
            result = run_agent(question)
        st.session_state.agent_history.append({
            "role": "assistant", "content": result["answer"],
            "steps": result.get("steps", [])})

    for msg in st.session_state.agent_history:
        if msg["role"] == "user":
            with st.chat_message("user"):
                st.write(msg["content"])
        else:
            with st.chat_message("assistant"):
                st.write(msg["content"])
                steps = msg.get("steps", [])
                if steps:
                    with st.expander(f"Agent reasoning — {len(steps)} tool calls"):
                        for i, step in enumerate(steps, 1):
                            tc = "#0066CC"
                            st.markdown(
                                f"<div class='cp-card' style='border-left:3px solid {tc};"
                                f"padding:10px 14px;'>"
                                f"<div style='font-size:0.8rem;font-weight:700;"
                                f"color:{tc};margin-bottom:3px;'>"
                                f"Step {i} — {step['tool'].replace('_',' ').title()}</div>"
                                f"<div style='font-size:0.76rem;color:#475569;'>"
                                f"Query: {str(step['input'])[:100]}</div></div>",
                                unsafe_allow_html=True)

    if st.session_state.agent_history:
        if st.button("Clear conversation"):
            st.session_state.agent_history = []
            st.rerun()

    st.markdown('<div class="cp-disclaimer">Privacy: Questions are processed by Groq AI. '
                'Do not enter identifying personal health information. '
                'Agent uses CDPH/CDC guidelines only.</div>',
                unsafe_allow_html=True)

#  PAGE: RESOURCES
# ─────────────────────────────────────────────────────────────────────────────
elif page == "Resources":
    page_header("Resources",
                "CDPH and CDC guidelines, immunization resources, and AI-generated "
                "plain-language factsheets in English and Spanish",
                "CDPH · CDC · AI-Generated")

    r_tab1, r_tab2, r_tab3, r_tab4 = st.tabs([
        "AI Factsheet Generator", "CDPH Guidelines",
        "School & Child Resources", "CDC & National"
    ])

    with r_tab1:
        st.markdown('<div class="cp-infobox">Generate plain-language health education '
                    'factsheets grounded in CDPH/CDC guidelines — in English or Spanish. '
                    'Designed for patients, parents, and community members.</div>',
                    unsafe_allow_html=True)

        fg1, fg2, fg3 = st.columns([2, 1.5, 1])
        with fg1:
            topic_options = [
                "Measles — What You Need to Know",
                "Pertussis (Whooping Cough) — Vaccine Recommendations",
                "Influenza — Why Get a Flu Shot Every Year",
                "RSV — Protecting Your Baby",
                "COVID-19 — Current Guidance",
                "MMR Vaccine — FAQ",
                "Tdap Vaccine — Who Needs It",
                "VFC Program — Free Vaccines for Children",
                "Childhood Vaccine Schedule — Birth to 6 Years",
                "Pregnancy Vaccines — What to Get and When",
                "Vaccines for Adults 65+",
                "Custom topic",
            ]
            selected_topic = st.selectbox("Topic", topic_options)
            custom_topic = st.text_input("Custom topic:",
                                          placeholder="e.g. Hepatitis A for food workers")
        with fg2:
            language = st.selectbox("Language", ["English", "Spanish (Español)"])
            audience = st.selectbox("Audience", [
                "General public / parents", "Healthcare providers",
                "School administrators", "Community health workers",
                "Pregnant individuals"])
        with fg3:
            format_type = st.selectbox("Format", [
                "FAQ (Q&A)", "Bullet summary",
                "Short narrative", "Step-by-step guide"])
            st.write("")
            generate_btn = st.button("Generate Factsheet", type="primary",
                                      use_container_width=True)

        if generate_btn:
            final_topic = (custom_topic.strip()
                           if selected_topic == "Custom topic" and custom_topic.strip()
                           else selected_topic)
            if not final_topic:
                st.error("Please select or enter a topic.")
            else:
                api_key = os.environ.get("GROQ_API_KEY", "")
                if not api_key:
                    st.error("Groq API key not configured.")
                else:
                    with st.spinner("Generating factsheet..."):
                        try:
                            from groq import Groq
                            client = Groq(api_key=api_key)
                            lang_instr = ("Write entirely in Spanish (Español)."
                                          if "Spanish" in language else "Write in plain English.")
                            fmt_map = {
                                "FAQ (Q&A)": "Format as 5-7 Q&A pairs.",
                                "Bullet summary": "Format as bullet point sections with headers.",
                                "Short narrative": "Write as 3-4 short paragraphs.",
                                "Step-by-step guide": "Format as numbered steps.",
                            }
                            prompt = (f"You are a CDPH public health educator. "
                                      f"Create a factsheet on: {final_topic}. "
                                      f"{lang_instr} {fmt_map.get(format_type,'')} "
                                      f"Audience: {audience}. Grounded in CDPH/CDC guidelines. "
                                      f"300-400 words. End with where to get more information.")
                            resp = client.chat.completions.create(
                                model="llama-3.3-70b-versatile",
                                messages=[{"role": "user", "content": prompt}],
                                max_tokens=600, temperature=0.2)
                            factsheet = resp.choices[0].message.content
                            st.divider()
                            st.markdown(
                                f"<div class='cp-card' style='border-top:3px solid #0066CC;'>"
                                f"<div style='font-size:1.1rem;font-weight:800;"
                                f"color:#0A2540;margin-bottom:4px;'>{final_topic}</div>"
                                f"<div style='font-size:0.75rem;color:#94A3B8;margin-bottom:16px;'>"
                                f"{language} · {audience} · Generated by CaliPulse AI</div></div>",
                                unsafe_allow_html=True)
                            st.markdown(factsheet)
                            st.download_button("Download Factsheet (.txt)",
                                               data=f"{final_topic}\n\n{factsheet}",
                                               file_name=f"{final_topic[:40]}.txt",
                                               mime="text/plain")
                        except Exception as e:
                            st.error(f"Error: {str(e)[:120]}")

    with r_tab2:
        sections = [
            ("Current Outbreak Guidance", "#C0152A", [
                ("Measles Outbreak Response — CDPH",
                 "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/measles.aspx",
                 "Current outbreak guidance, case investigation, and MMR recommendations"),
                ("Pertussis Surveillance & Control",
                 "https://www.cdph.ca.gov/Programs/CID/DCDC/pages/immunization/pertussis.aspx",
                 "Case definitions, outbreak protocols, PEP guidance"),
                ("RSV Guidance & Nirsevimab",
                 "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/rsv.aspx",
                 "Nirsevimab eligibility extended through April 30, 2026"),
            ]),
            ("Immunization Schedules", "#0066CC", [
                ("Childhood Immunization Schedule",
                 "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/child/default.aspx",
                 "Birth through 18 years — ACIP/CDPH recommended schedule"),
                ("Adult Immunization Schedule",
                 "https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Immunization/adult/default.aspx",
                 "19 years and older — all recommended vaccines"),
                ("EZIZ — Immunization Education",
                 "https://eziz.cdph.ca.gov/",
                 "CDPH training hub for immunization providers"),
            ]),
        ]
        for title, color, resources in sections:
            st.markdown(
                f"<div style='background:{color};border-radius:6px;"
                f"padding:8px 16px;margin:16px 0 8px;'>"
                f"<span style='color:#fff;font-weight:700;font-size:0.88rem;'>"
                f"{title}</span></div>",
                unsafe_allow_html=True)
            for i in range(0, len(resources), 2):
                row = resources[i:i+2]
                cols = st.columns(2)
                for j, (rtitle, url, desc) in enumerate(row):
                    with cols[j]:
                        st.markdown(
                            f"<div class='cp-resource'>"
                            f"<div class='cp-resource-title'>{rtitle}</div>"
                            f"<div class='cp-resource-desc'>{desc}</div></div>",
                            unsafe_allow_html=True)
                        st.link_button("Open", url, use_container_width=True)

    with r_tab3:
        st.markdown('<div class="cp-infobox success">'
                    '<strong>California School Entry Requirements</strong><br>'
                    'Kindergarten (TK/K): Hep B (3), DTaP (5), Polio/IPV (4), '
                    'MMR (2), Varicella (2)<br>'
                    '7th Grade: Tdap booster (1 dose)<br>'
                    'Medical exemptions only since 2020 (SB 276)'
                    '</div>', unsafe_allow_html=True)
        child_resources = [
            ("Bright Futures Schedule — AAP",
             "https://brightfutures.aap.org/", "AAP well-child care schedule"),
            ("CDC Immunization Scheduler",
             "https://www2a.cdc.gov/vaccines/childquiz/",
             "Interactive tool: enter child's age to see vaccines needed"),
            ("VFC — Free Vaccines for Children",
             "https://eziz.cdph.ca.gov/", "Free vaccines for eligible children"),
            ("CA Digital Vaccine Record",
             "https://myvaccinerecord.cdph.ca.gov/",
             "Official California vaccine records online"),
        ]
        for i in range(0, len(child_resources), 2):
            row = child_resources[i:i+2]
            cols = st.columns(2)
            for j, (rtitle, url, desc) in enumerate(row):
                with cols[j]:
                    st.markdown(
                        f"<div class='cp-resource'>"
                        f"<div class='cp-resource-title'>{rtitle}</div>"
                        f"<div class='cp-resource-desc'>{desc}</div></div>",
                        unsafe_allow_html=True)
                    st.link_button("Open", url, use_container_width=True)

    with r_tab4:
        nat_resources = [
            ("CDC Vaccines & Immunizations",
             "https://www.cdc.gov/vaccines/", "Main CDC vaccine hub"),
            ("CDC FluView Dashboard",
             "https://www.cdc.gov/flu/weekly/",
             "Weekly national influenza surveillance"),
            ("ACIP Immunization Schedules",
             "https://www.cdc.gov/vaccines/schedules/",
             "Official ACIP-recommended schedules"),
            ("Vaccines.gov — Federal Finder",
             "https://www.vaccines.gov/",
             "Find any vaccine by ZIP code nationwide"),
            ("CDC Travelers' Health",
             "https://wwwnc.cdc.gov/travel/",
             "Destination-specific vaccine recommendations"),
            ("Vaccine Information Statements",
             "https://www.cdc.gov/vaccines/hcp/vis/",
             "Official VIS sheets in 30+ languages"),
        ]
        for i in range(0, len(nat_resources), 3):
            row = nat_resources[i:i+3]
            cols = st.columns(3)
            for j, (rtitle, url, desc) in enumerate(row):
                with cols[j]:
                    st.markdown(
                        f"<div class='cp-resource'>"
                        f"<div class='cp-resource-title'>{rtitle}</div>"
                        f"<div class='cp-resource-desc'>{desc}</div></div>",
                        unsafe_allow_html=True)
                    st.link_button("Open", url, use_container_width=True)
