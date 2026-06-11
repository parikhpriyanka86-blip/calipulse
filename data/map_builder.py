"""
CaliPulse — Folium ESRI Map Builder
Shared helper for all CA county maps using Leaflet.js + ESRI World Street Map
Same tile service as ArcGIS Online — standard approach used by CDC and state health depts
"""

import folium
from folium.plugins import MarkerCluster
import streamlit as st
try:
    from streamlit_folium import st_folium
except ImportError:
    st_folium = None


ESRI_TILES = (
    "https://server.arcgisonline.com/ArcGIS/rest/services/"
    "World_Street_Map/MapServer/tile/{z}/{y}/{x}"
)
ESRI_ATTR = (
    "Tiles &copy; Esri &mdash; Source: Esri, DeLorme, NAVTEQ, USGS, "
    "Intermap, iPC, NRCAN, Esri Japan, METI, Esri China (Hong Kong), "
    "Esri (Thailand), TomTom, 2012"
)

# CA center and default zoom
CA_CENTER = [37.5, -119.5]
CA_ZOOM = 6


def _coverage_color(value, thresholds=(85, 90, 95)):
    """Return hex color for a coverage percentage."""
    if value >= thresholds[2]:   return "#00875A"   # green  — above target
    elif value >= thresholds[1]: return "#0066CC"   # blue   — adequate
    elif value >= thresholds[0]: return "#B45309"   # amber  — below target
    else:                        return "#C0152A"   # red    — high risk


def _risk_color(score):
    """Return hex color for a risk score 0-100."""
    if score >= 60:   return "#C0152A"
    elif score >= 40: return "#EA580C"
    elif score >= 25: return "#B45309"
    elif score >= 12: return "#0066CC"
    else:             return "#00875A"


def build_coverage_map(county_data, exemption_data, vaccine_label="MMR",
                       highlight_outbreak=None):
    """
    Build Folium ESRI map for county vaccination coverage.
    
    Args:
        county_data: dict {county_name: coverage_pct}
        exemption_data: dict {county_name: exemption_pct}
        vaccine_label: string for tooltip
        highlight_outbreak: set of county names with active outbreaks
    """
    from data.analytics_data import COUNTY_COORDS

    m = folium.Map(
        location=CA_CENTER,
        zoom_start=CA_ZOOM,
        tiles=ESRI_TILES,
        attr=ESRI_ATTR,
        prefer_canvas=True
    )

    highlight_outbreak = highlight_outbreak or set()

    for county, coverage in county_data.items():
        if county not in COUNTY_COORDS:
            continue

        lat, lon = COUNTY_COORDS[county]
        color = _coverage_color(coverage)
        exemp = exemption_data.get(county, 0)
        has_outbreak = county in highlight_outbreak

        # Size: slightly larger if below threshold or has outbreak
        radius = 14 if coverage < 90 or has_outbreak else 11

        # Tooltip HTML
        outbreak_line = (
            f"<br><span style='color:#C0152A;font-weight:700;'>"
            f"⚠ Active outbreak</span>"
            if has_outbreak else ""
        )
        tooltip = (
            f"<div style='font-family:Inter,sans-serif;min-width:160px;'>"
            f"<div style='font-size:13px;font-weight:700;color:#0A2540;"
            f"margin-bottom:4px;'>{county} County</div>"
            f"<div style='font-size:12px;color:{color};font-weight:700;'>"
            f"{vaccine_label}: {coverage:.1f}%</div>"
            f"<div style='font-size:11px;color:#64748B;margin-top:2px;'>"
            f"Exemption rate: {exemp:.1f}%</div>"
            f"{outbreak_line}</div>"
        )

        # Outbreak counties get white border ring
        if has_outbreak:
            folium.CircleMarker(
                location=[lat, lon],
                radius=radius + 4,
                color="#FFFFFF",
                weight=3,
                fill=False,
                opacity=0.9,
            ).add_to(m)

        folium.CircleMarker(
            location=[lat, lon],
            radius=radius,
            color="#FFFFFF",
            weight=1.5,
            fill=True,
            fill_color=color,
            fill_opacity=0.85,
            tooltip=folium.Tooltip(tooltip, sticky=False),
        ).add_to(m)

    # Legend
    legend_html = """
    <div style="position:fixed;bottom:28px;left:28px;z-index:1000;
                background:#FFFFFF;border:1px solid #E1E8F0;
                border-radius:8px;padding:12px 16px;
                font-family:Inter,sans-serif;box-shadow:0 2px 8px rgba(0,0,0,.12);">
      <div style="font-size:11px;font-weight:700;color:#0A2540;
                  text-transform:uppercase;letter-spacing:0.06em;
                  margin-bottom:8px;">Coverage Level</div>
      <div style="display:flex;flex-direction:column;gap:5px;">
        <div><span style="display:inline-block;width:12px;height:12px;
             border-radius:50%;background:#00875A;margin-right:7px;
             vertical-align:middle;"></span>
             <span style="font-size:11px;color:#334155;">Above 95% — Herd immunity</span></div>
        <div><span style="display:inline-block;width:12px;height:12px;
             border-radius:50%;background:#0066CC;margin-right:7px;
             vertical-align:middle;"></span>
             <span style="font-size:11px;color:#334155;">90–95% — Adequate</span></div>
        <div><span style="display:inline-block;width:12px;height:12px;
             border-radius:50%;background:#B45309;margin-right:7px;
             vertical-align:middle;"></span>
             <span style="font-size:11px;color:#334155;">85–90% — Below target</span></div>
        <div><span style="display:inline-block;width:12px;height:12px;
             border-radius:50%;background:#C0152A;margin-right:7px;
             vertical-align:middle;"></span>
             <span style="font-size:11px;color:#334155;">Below 85% — High risk</span></div>
      </div>
      <div style="font-size:10px;color:#94A3B8;margin-top:8px;
                  border-top:1px solid #E1E8F0;padding-top:6px;">
        Leaflet.js · ESRI World Street Map
      </div>
    </div>
    """
    m.get_root().html.add_child(folium.Element(legend_html))

    return m


def build_risk_map(risk_df, show_outbreaks=True):
    """
    Build Folium ESRI map for population health risk scores.
    
    Args:
        risk_df: DataFrame with columns: county, risk_score, tier,
                 tier_color, has_active_outbreak, active_diseases
    """
    from data.analytics_data import COUNTY_COORDS

    m = folium.Map(
        location=CA_CENTER,
        zoom_start=CA_ZOOM,
        tiles=ESRI_TILES,
        attr=ESRI_ATTR,
        prefer_canvas=True
    )

    for _, row in risk_df.iterrows():
        county = row["county"]
        if county not in COUNTY_COORDS:
            continue

        lat, lon = COUNTY_COORDS[county]
        color = row["tier_color"]
        score = row["risk_score"]
        has_outbreak = row["has_active_outbreak"] and show_outbreaks

        radius = max(9, min(22, int(score / 4)))

        outbreak_line = (
            f"<br><span style='color:#C0152A;font-weight:700;'>"
            f"Active: {row['active_diseases']}</span>"
            if has_outbreak else ""
        )
        tooltip = (
            f"<div style='font-family:Inter,sans-serif;min-width:170px;'>"
            f"<div style='font-size:13px;font-weight:700;color:#0A2540;"
            f"margin-bottom:4px;'>{county} County</div>"
            f"<div style='font-size:13px;font-weight:800;color:{color};'>"
            f"Risk Score: {score:.0f}</div>"
            f"<div style='font-size:11px;color:#64748B;margin-top:2px;'>"
            f"Tier: {row['tier']}</div>"
            f"<div style='font-size:11px;color:#64748B;'>"
            f"MMR: {row['mmr_coverage']:.1f}% · Exemption: {row['exemption_rate']:.1f}%"
            f"</div>{outbreak_line}</div>"
        )

        # White ring for outbreak counties
        if has_outbreak:
            folium.CircleMarker(
                location=[lat, lon],
                radius=radius + 5,
                color="#FFFFFF",
                weight=3,
                fill=False,
                opacity=0.95,
            ).add_to(m)

        folium.CircleMarker(
            location=[lat, lon],
            radius=radius,
            color="rgba(255,255,255,0.6)",
            weight=1.5,
            fill=True,
            fill_color=color,
            fill_opacity=0.88,
            tooltip=folium.Tooltip(tooltip, sticky=False),
        ).add_to(m)

    # Legend
    legend_html = """
    <div style="position:fixed;bottom:28px;left:28px;z-index:1000;
                background:#FFFFFF;border:1px solid #E1E8F0;
                border-radius:8px;padding:12px 16px;
                font-family:Inter,sans-serif;box-shadow:0 2px 8px rgba(0,0,0,.12);">
      <div style="font-size:11px;font-weight:700;color:#0A2540;
                  text-transform:uppercase;letter-spacing:0.06em;
                  margin-bottom:8px;">Outbreak Risk Score</div>
      <div style="display:flex;flex-direction:column;gap:5px;">
        <div><span style="display:inline-block;width:12px;height:12px;
             border-radius:50%;background:#C0152A;margin-right:7px;
             vertical-align:middle;"></span>
             <span style="font-size:11px;color:#334155;">Critical (≥ 60)</span></div>
        <div><span style="display:inline-block;width:12px;height:12px;
             border-radius:50%;background:#EA580C;margin-right:7px;
             vertical-align:middle;"></span>
             <span style="font-size:11px;color:#334155;">High (40–59)</span></div>
        <div><span style="display:inline-block;width:12px;height:12px;
             border-radius:50%;background:#B45309;margin-right:7px;
             vertical-align:middle;"></span>
             <span style="font-size:11px;color:#334155;">Moderate (25–39)</span></div>
        <div><span style="display:inline-block;width:12px;height:12px;
             border-radius:50%;background:#0066CC;margin-right:7px;
             vertical-align:middle;"></span>
             <span style="font-size:11px;color:#334155;">Low-Moderate (12–24)</span></div>
        <div><span style="display:inline-block;width:12px;height:12px;
             border-radius:50%;background:#00875A;margin-right:7px;
             vertical-align:middle;"></span>
             <span style="font-size:11px;color:#334155;">Low (&lt; 12)</span></div>
      </div>
      <div style="font-size:10px;color:#94A3B8;margin-top:8px;
                  border-top:1px solid #E1E8F0;padding-top:6px;">
        Larger dot + white ring = active outbreak<br>
        Leaflet.js · ESRI World Street Map
      </div>
    </div>
    """
    m.get_root().html.add_child(folium.Element(legend_html))

    return m


def build_school_map(county_avg_df):
    """
    Build Folium ESRI map for school immunization coverage by county.
    
    Args:
        county_avg_df: DataFrame with columns: county, avg_mmr,
                       avg_exemption, schools, below_90
    """
    from data.analytics_data import COUNTY_COORDS

    m = folium.Map(
        location=CA_CENTER,
        zoom_start=CA_ZOOM,
        tiles=ESRI_TILES,
        attr=ESRI_ATTR,
        prefer_canvas=True
    )

    for _, row in county_avg_df.iterrows():
        county = row["county"]
        if county not in COUNTY_COORDS:
            continue

        lat, lon = COUNTY_COORDS[county]
        mmr = row["avg_mmr"]
        color = _coverage_color(mmr)
        n_schools = row.get("schools", 1)
        below = row.get("below_90", 0)

        # Scale dot by number of schools assessed
        radius = max(9, min(22, int(n_schools * 2.5)))

        below_line = (
            f"<br><span style='color:#C0152A;font-size:11px;'>"
            f"⚠ {int(below)} school(s) below 90%</span>"
            if below > 0 else ""
        )
        tooltip = (
            f"<div style='font-family:Inter,sans-serif;min-width:170px;'>"
            f"<div style='font-size:13px;font-weight:700;color:#0A2540;"
            f"margin-bottom:4px;'>{county} County</div>"
            f"<div style='font-size:13px;font-weight:800;color:{color};'>"
            f"Avg MMR: {mmr:.1f}%</div>"
            f"<div style='font-size:11px;color:#64748B;margin-top:2px;'>"
            f"Exemption: {row['avg_exemption']:.1f}% · "
            f"{int(n_schools)} school(s) assessed</div>"
            f"{below_line}</div>"
        )

        folium.CircleMarker(
            location=[lat, lon],
            radius=radius,
            color="#FFFFFF",
            weight=1.5,
            fill=True,
            fill_color=color,
            fill_opacity=0.85,
            tooltip=folium.Tooltip(tooltip, sticky=False),
        ).add_to(m)

    # Legend
    legend_html = """
    <div style="position:fixed;bottom:28px;left:28px;z-index:1000;
                background:#FFFFFF;border:1px solid #E1E8F0;
                border-radius:8px;padding:12px 16px;
                font-family:Inter,sans-serif;box-shadow:0 2px 8px rgba(0,0,0,.12);">
      <div style="font-size:11px;font-weight:700;color:#0A2540;
                  text-transform:uppercase;letter-spacing:0.06em;
                  margin-bottom:8px;">School MMR Coverage</div>
      <div style="display:flex;flex-direction:column;gap:5px;">
        <div><span style="display:inline-block;width:12px;height:12px;
             border-radius:50%;background:#00875A;margin-right:7px;
             vertical-align:middle;"></span>
             <span style="font-size:11px;color:#334155;">Above 95% — Herd immunity</span></div>
        <div><span style="display:inline-block;width:12px;height:12px;
             border-radius:50%;background:#0066CC;margin-right:7px;
             vertical-align:middle;"></span>
             <span style="font-size:11px;color:#334155;">90–95% — Adequate</span></div>
        <div><span style="display:inline-block;width:12px;height:12px;
             border-radius:50%;background:#B45309;margin-right:7px;
             vertical-align:middle;"></span>
             <span style="font-size:11px;color:#334155;">85–90% — Below target</span></div>
        <div><span style="display:inline-block;width:12px;height:12px;
             border-radius:50%;background:#C0152A;margin-right:7px;
             vertical-align:middle;"></span>
             <span style="font-size:11px;color:#334155;">Below 85% — High risk</span></div>
      </div>
      <div style="font-size:10px;color:#94A3B8;margin-top:8px;
                  border-top:1px solid #E1E8F0;padding-top:6px;">
        Dot size = schools assessed · Leaflet.js · ESRI World Street Map
      </div>
    </div>
    """
    m.get_root().html.add_child(folium.Element(legend_html))

    return m


def render_folium_map(m, height=500, key=None):
    """Render a Folium map in Streamlit."""
    if st_folium is None:
        st.error("streamlit-folium not installed. Run: pip install streamlit-folium")
        return
    st_folium(m, width=None, height=height,
              returned_objects=[], key=key)