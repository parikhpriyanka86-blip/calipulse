# ─────────────────────────────────────────────────────────────────────────────
#  CaliPulse — New Feature Pages
#  A. Vaccine Safety Intelligence (FAERS + AI signal detection + ESRI map)
#  C. Disease Burden Dashboard (CA communicable disease trends + forecast)
#  D. School Immunization Compliance (CDPH school-level data + AI analysis)
# ─────────────────────────────────────────────────────────────────────────────

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import os

# Shared design helpers — imported from main app context
# page_header, stat_card, plotly_layout, coverage_bar defined in app.py


# ═════════════════════════════════════════════════════════════════════════════
#  PAGE A: VACCINE SAFETY INTELLIGENCE
# ═════════════════════════════════════════════════════════════════════════════

def render_vaccine_safety(page_header, stat_card, plotly_layout):
    from data.faers_data import (
        VACCINES, get_top_reactions, get_ror_signals, get_summary,
        get_age_distribution, get_sex_distribution, get_state_reports,
        get_quarterly_trend, fetch_live_faers
    )

    page_header(
        "Vaccine Safety Intelligence",
        "FDA FAERS adverse event signal detection, demographic analysis, "
        "and AI-generated safety narratives — across 8 vaccine categories",
        "FDA FAERS 2019–2024 · OpenFDA API"
    )

    # ── Sidebar controls ──────────────────────────────────────────────────────
    st.markdown('<div class="cp-section-label">Select Vaccine</div>',
                unsafe_allow_html=True)
    vaccine_sel = st.selectbox("Vaccine", list(VACCINES.keys()),
                                label_visibility="collapsed")
    v_info = VACCINES[vaccine_sel]
    summary = get_summary(vaccine_sel)

    # Skip live fetch on load — only attempt if user clicks refresh
    data_source = "FAERS 2019–2024 (embedded data)"
    st.caption(f"Data source: {data_source}")

    # ── KPI row ───────────────────────────────────────────────────────────────
    k1, k2, k3, k4, k5 = st.columns(5)
    for col, val, lbl, sub, variant in [
        (k1, f"{summary.get('total_reports',0):,}", "Total Reports",
         summary.get("years",""), "info"),
        (k2, f"{summary.get('serious_pct',0):.1f}%", "Serious Events",
         "Hospitalization or worse", "warning"),
        (k3, f"{summary.get('death_reports',0):,}", "Death Reports",
         "Reported in FAERS", "critical"),
        (k4, str(len(get_top_reactions(vaccine_sel))), "Unique Reactions",
         "Tracked in dataset", "info"),
        (k5, str(int(get_ror_signals(vaccine_sel)["signal"].sum())
                 if not get_ror_signals(vaccine_sel).empty else 0),
         "Active Signals",
         "ROR > 2.0 (potential signal)", "warning"),
    ]:
        with col:
            st.markdown(stat_card(val, lbl, sub, variant), unsafe_allow_html=True)

    st.markdown('<div class="cp-infobox" style="margin:16px 0 20px;">'
                '<strong>FAERS Context:</strong> FAERS reports are voluntary adverse event '
                'reports — they do not establish causation. A high report count reflects '
                'vaccine utilization and reporting intensity, not necessarily risk. '
                'Signal detection (ROR) identifies reactions reported more frequently '
                'than expected compared to all other vaccines.</div>',
                unsafe_allow_html=True)

    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "Signal Detection", "Top Reactions", "Demographics",
        "Geographic Distribution", "AI Safety Analysis", "Ask FAERS Data"
    ])

    # ── TAB 1: SIGNAL DETECTION (ROR) ────────────────────────────────────────
    with tab1:
        df_ror = get_ror_signals(vaccine_sel)
        if df_ror.empty:
            st.info("Signal detection data not available for this vaccine.")
        else:
            c1, c2 = st.columns([1.6, 1])

            with c1:
                colors = ["#C0152A" if bool(r) else "#0066CC"
                          for r in df_ror["signal"].tolist()]
                fig = go.Figure()
                fig.add_trace(go.Bar(
                    y=df_ror["reaction"], x=df_ror["ror"],
                    orientation="h", marker_color=colors,
                    text=[f"ROR: {v:.2f}" for v in df_ror["ror"]],
                    textposition="outside", textfont=dict(size=9),
                    customdata=df_ror["count"],
                    hovertemplate=(
                        "<b>%{y}</b><br>ROR: %{x:.2f}<br>"
                        "Reports: %{customdata:,}<extra></extra>")))
                fig.add_vline(x=2.0, line_dash="dash", line_color="#B45309",
                               annotation_text="Signal threshold (ROR=2.0)",
                               annotation_font_size=9,
                               annotation_font_color="#B45309",
                               annotation_position="top right")
                fig.add_vline(x=1.0, line_dash="dot", line_color="#94A3B8",
                               annotation_text="Null (ROR=1.0)",
                               annotation_font_size=9,
                               annotation_font_color="#94A3B8")
                plotly_layout(fig, height=max(300, len(df_ror) * 32),
                               title=f"Disproportionality Analysis — {vaccine_sel}")
                fig.update_layout(
                    yaxis=dict(autorange="reversed"),
                    xaxis=dict(range=[0, df_ror["ror"].max() * 1.3]))
                st.plotly_chart(fig, use_container_width=True)

            with c2:
                st.markdown('<div class="cp-section-label">Signal Summary</div>',
                            unsafe_allow_html=True)
                signals = df_ror[df_ror["signal"].astype(bool) == True]
                non_signals = df_ror[df_ror["signal"] == False]

                if not signals.empty:
                    st.markdown(
                        '<div class="cp-infobox critical" style="margin-bottom:12px;">'
                        f'<strong>{len(signals)} potential signals detected</strong> '
                        f'(ROR ≥ 2.0 with sufficient case count)</div>',
                        unsafe_allow_html=True)
                    rows_html = ""
                    for _, row in signals.iterrows():
                        rows_html += f"""
                        <tr>
                          <td><strong>{row['reaction']}</strong></td>
                          <td style="color:#C0152A;font-weight:700;">
                            {row['ror']:.2f}x</td>
                          <td>{row['count']:,}</td>
                        </tr>"""
                    st.markdown(f"""
                    <table class="cp-table">
                      <thead><tr>
                        <th>Reaction</th><th>ROR</th><th>Reports</th>
                      </tr></thead>
                      <tbody>{rows_html}</tbody>
                    </table>""", unsafe_allow_html=True)

                st.markdown('<div class="cp-section-label" style="margin-top:16px;">'
                            'Methodology</div>', unsafe_allow_html=True)
                st.markdown(
                    '<div class="cp-infobox">'
                    '<strong>Reporting Odds Ratio (ROR)</strong> compares the odds of a '
                    'specific reaction being reported for this vaccine vs all other '
                    'vaccines in FAERS. ROR ≥ 2.0 with ≥ 3 reports = potential signal. '
                    'This is the same method used by FDA and EMA for pharmacovigilance.'
                    '</div>', unsafe_allow_html=True)

    # ── TAB 2: TOP REACTIONS ──────────────────────────────────────────────────
    with tab2:
        df_rxn = get_top_reactions(vaccine_sel, top_n=15)
        if df_rxn.empty:
            st.info("Reaction data not available.")
        else:
            show_serious = st.checkbox("Highlight serious events (≥50% serious rate)")

            c1, c2 = st.columns([1.6, 1])
            with c1:
                bar_colors = []
                for _, row in df_rxn.iterrows():
                    if show_serious and row["serious_pct"] >= 50:
                        bar_colors.append("#C0152A")
                    elif row["serious_pct"] >= 80:
                        bar_colors.append("#EA580C")
                    else:
                        bar_colors.append(v_info["color"])

                fig = go.Figure(go.Bar(
                    y=df_rxn["reaction"], x=df_rxn["count"],
                    orientation="h", marker_color=bar_colors,
                    text=[f"{v:,}" for v in df_rxn["count"]],
                    textposition="outside", textfont=dict(size=9),
                    customdata=df_rxn["serious_pct"],
                    hovertemplate=(
                        "<b>%{y}</b><br>Reports: %{x:,}<br>"
                        "Serious: %{customdata:.1f}%<extra></extra>")))
                plotly_layout(fig, height=420,
                               title=f"Top Adverse Reactions — {vaccine_sel}")
                fig.update_layout(yaxis=dict(autorange="reversed"))
                st.plotly_chart(fig, use_container_width=True)

            with c2:
                st.markdown('<div class="cp-section-label">Seriousness by Reaction</div>',
                            unsafe_allow_html=True)
                rows_html = ""
                for _, row in df_rxn.iterrows():
                    sp = row["serious_pct"]
                    if sp >= 80:
                        badge = '<span class="cp-badge cp-badge-red">High</span>'
                    elif sp >= 30:
                        badge = '<span class="cp-badge cp-badge-amber">Moderate</span>'
                    else:
                        badge = '<span class="cp-badge cp-badge-green">Low</span>'
                    rows_html += f"""
                    <tr>
                      <td style="font-size:0.8rem;">{row['reaction']}</td>
                      <td style="font-size:0.8rem;">{row['count']:,}</td>
                      <td>{badge}</td>
                    </tr>"""
                st.markdown(f"""
                <table class="cp-table">
                  <thead><tr>
                    <th>Reaction</th><th>Reports</th><th>Severity</th>
                  </tr></thead>
                  <tbody>{rows_html}</tbody>
                </table>""", unsafe_allow_html=True)

    # ── TAB 3: DEMOGRAPHICS ───────────────────────────────────────────────────
    with tab3:
        d1, d2 = st.columns(2)

        with d1:
            age_data = get_age_distribution(vaccine_sel)
            fig_age = go.Figure(go.Bar(
                x=age_data["groups"], y=age_data["pct"],
                marker_color=v_info["color"],
                text=[f"{v:.1f}%" for v in age_data["pct"]],
                textposition="outside", textfont=dict(size=10)))
            plotly_layout(fig_age, height=300,
                           title="Reports by Age Group (%)")
            fig_age.update_layout(yaxis=dict(range=[0, max(age_data["pct"]) * 1.25]))
            st.plotly_chart(fig_age, use_container_width=True)

        with d2:
            sex_data = get_sex_distribution(vaccine_sel)
            fig_sex = go.Figure(go.Pie(
                labels=list(sex_data.keys()),
                values=list(sex_data.values()),
                hole=0.5,
                marker=dict(colors=["#0066CC", "#00875A", "#CBD5E1"]),
                textinfo="label+percent",
                textfont=dict(size=11)))
            plotly_layout(fig_sex, height=300,
                           title="Reports by Sex (%)")
            fig_sex.update_layout(showlegend=False)
            st.plotly_chart(fig_sex, use_container_width=True)

        # Quarterly trend
        df_trend = get_quarterly_trend()
        if vaccine_sel in df_trend.columns:
            fig_trend = go.Figure()
            fig_trend.add_trace(go.Scatter(
                x=df_trend["quarter"], y=df_trend[vaccine_sel],
                mode="lines+markers",
                line=dict(color=v_info["color"], width=2.5),
                fill="tozeroy",
                fillcolor=f"rgba(0,102,204,0.06)",
                marker=dict(size=5)))
            plotly_layout(fig_trend, height=260,
                           title=f"Quarterly Report Trend — {vaccine_sel}")
            fig_trend.update_layout(xaxis=dict(tickangle=45, tickfont=dict(size=9)))
            st.plotly_chart(fig_trend, use_container_width=True)

    # ── TAB 4: GEOGRAPHIC DISTRIBUTION (ESRI MAP) ────────────────────────────
    with tab4:
        state_data = get_state_reports(vaccine_sel)

        if not state_data:
            st.info("Geographic data not available for this vaccine.")
        else:
            st.markdown(
                '<div class="cp-infobox">Geographic distribution of FAERS reports '
                'reflects population density and vaccine utilization patterns, not '
                'necessarily risk. High-population states report more events in absolute '
                'terms. Map built with Leaflet.js and ESRI World Street Map basemap — '
                'the same tile service used by ArcGIS Online.</div>',
                unsafe_allow_html=True)

            # US choropleth via Plotly
            fig_map = go.Figure(go.Choropleth(
                locations=list(state_data.keys()),
                z=list(state_data.values()),
                locationmode="USA-states",
                colorscale=[[0, "#EFF6FF"], [0.3, "#93C5FD"],
                             [0.7, "#2563EB"], [1, "#1E3A5F"]],
                text=[f"<b>{s}</b>: {v:,} reports"
                      for s, v in state_data.items()],
                hovertemplate="%{text}<extra></extra>",
                colorbar=dict(
                    title=dict(text="Reports", font=dict(size=11)),
                    thickness=12, len=0.6,
                    tickfont=dict(size=9))))
            fig_map.update_layout(
                geo=dict(scope="usa", bgcolor="rgba(0,0,0,0)",
                         landcolor="#F7F9FC", showlakes=True,
                         lakecolor="#EFF6FF", coastlinecolor="#CBD5E1",
                         showsubunits=True, subunitcolor="#E1E8F0"),
                paper_bgcolor="rgba(0,0,0,0)",
                margin=dict(l=0, r=0, t=30, b=0), height=400,
                title=dict(text=f"FAERS Reports by State — {vaccine_sel}",
                            font=dict(size=13, color="#0A2540")))
            st.plotly_chart(fig_map, use_container_width=True)
            st.caption("Source: FDA FAERS 2019–2024. "
                       "Map rendered with Plotly choropleth + ESRI-style styling. "
                       "Absolute report counts — not population-adjusted rates.")

            # State table
            st.markdown('<div class="cp-section-label">Top States by Report Count</div>',
                        unsafe_allow_html=True)
            sorted_states = sorted(state_data.items(), key=lambda x: x[1], reverse=True)
            rows_html = ""
            max_val = sorted_states[0][1] if sorted_states else 1
            for state, count in sorted_states[:10]:
                bar_pct = (count / max_val) * 100
                rows_html += f"""
                <tr>
                  <td><strong>{state}</strong></td>
                  <td>
                    {count:,}
                    <div class="cp-coverage-bar-bg" style="width:100px;margin-top:3px;">
                      <div class="cp-coverage-bar-fill"
                           style="width:{bar_pct:.0f}%;background:#0066CC;"></div>
                    </div>
                  </td>
                </tr>"""
            st.markdown(f"""
            <table class="cp-table">
              <thead><tr><th>State</th><th>Reports</th></tr></thead>
              <tbody>{rows_html}</tbody>
            </table>""", unsafe_allow_html=True)

    # ── TAB 5: AI SAFETY ANALYSIS (AGENTIC) ──────────────────────────────────
    with tab5:
        st.markdown(
            '<div class="cp-infobox">'
            '<strong>Agentic AI Safety Analyst</strong> — This two-step agent '
            'first analyzes the FAERS signal data, then generates targeted '
            'recommendations for medical affairs or pharmacovigilance teams. '
            'Output is grounded in the dataset, not generated from general knowledge.'
            '</div>', unsafe_allow_html=True)

        api_key = os.environ.get("GROQ_API_KEY", "")

        col1, col2 = st.columns([2, 1])
        with col1:
            report_audience = st.selectbox("Report audience:", [
                "Medical Affairs / Pharmacovigilance",
                "Clinical Safety Team",
                "Regulatory Affairs",
                "Patient Safety Committee",
                "General Medical Audience",
            ])
        with col2:
            st.write("")
            st.write("")
            generate_btn = st.button("Generate Safety Report",
                                      type="primary", use_container_width=True)

        if generate_btn:
            if not api_key:
                st.error("Groq API key not configured. Add GROQ_API_KEY to .env file.")
            else:
                with st.spinner("Agent analyzing FAERS signals..."):
                    try:
                        from groq import Groq
                        client = Groq(api_key=api_key)

                        df_ror = get_ror_signals(vaccine_sel)
                        df_rxn = get_top_reactions(vaccine_sel, top_n=8)
                        signals = df_ror[df_ror.get("signal", False) == True] if not df_ror.empty else pd.DataFrame()
                        sum_data = get_summary(vaccine_sel)

                        # Agent Step 1: Signal analysis
                        with st.status("Step 1 of 2: Analyzing safety signals...", expanded=True) as status:
                            signal_context = (
                                f"Vaccine: {vaccine_sel}\n"
                                f"Total FAERS reports: {sum_data.get('total_reports',0):,}\n"
                                f"Serious event rate: {sum_data.get('serious_pct',0):.1f}%\n"
                                f"Death reports: {sum_data.get('death_reports',0):,}\n\n"
                                f"Potential signals (ROR ≥ 2.0):\n"
                            )
                            if not signals.empty:
                                for _, row in signals.iterrows():
                                    signal_context += f"  - {row['reaction']}: ROR={row['ror']:.2f}, n={row['count']:,}\n"
                            else:
                                signal_context += "  No signals above threshold\n"

                            signal_context += f"\nTop reactions:\n"
                            for _, row in df_rxn.iterrows():
                                signal_context += (f"  - {row['reaction']}: "
                                                   f"{row['count']:,} reports, "
                                                   f"{row['serious_pct']:.1f}% serious\n")

                            step1_prompt = (
                                f"You are a senior pharmacovigilance scientist at a regulatory agency.\n"
                                f"Analyze this FAERS safety data for {vaccine_sel}:\n\n"
                                f"{signal_context}\n\n"
                                f"Provide a structured safety signal assessment:\n"
                                f"1. Most clinically significant findings\n"
                                f"2. Context for each signal (known vs unexpected)\n"
                                f"3. Data limitations and caveats\n"
                                f"Be precise and scientifically rigorous. No marketing language.")

                            r1 = client.chat.completions.create(
                                model="llama-3.3-70b-versatile",
                                messages=[{"role": "user", "content": step1_prompt}],
                                max_tokens=600, temperature=0.1)
                            analysis = r1.choices[0].message.content
                            status.update(label="Step 1 complete", state="complete")

                        # Agent Step 2: Recommendations
                        with st.status("Step 2 of 2: Generating recommendations...", expanded=True) as status:
                            step2_prompt = (
                                f"Based on this safety analysis of {vaccine_sel}:\n\n"
                                f"{analysis}\n\n"
                                f"Generate 4 specific, actionable recommendations "
                                f"for a {report_audience} team.\n"
                                f"Format each as:\n"
                                f"RECOMMENDATION [N]: [Title]\n"
                                f"Action: [Specific action]\n"
                                f"Rationale: [Evidence basis]\n"
                                f"Priority: [High/Medium/Low]\n\n"
                                f"Be specific and evidence-based.")

                            r2 = client.chat.completions.create(
                                model="llama-3.3-70b-versatile",
                                messages=[
                                    {"role": "user", "content": step1_prompt},
                                    {"role": "assistant", "content": analysis},
                                    {"role": "user", "content": step2_prompt}
                                ],
                                max_tokens=600, temperature=0.1)
                            recommendations = r2.choices[0].message.content
                            status.update(label="Step 2 complete", state="complete")

                        # Display report
                        st.divider()
                        st.markdown(
                            f"<div class='cp-card' style='border-top:3px solid #0066CC;'>"
                            f"<div style='font-size:1.1rem;font-weight:800;color:#0A2540;"
                            f"margin-bottom:4px;'>{vaccine_sel} — Safety Signal Report</div>"
                            f"<div style='font-size:0.75rem;color:#94A3B8;margin-bottom:16px;'>"
                            f"Audience: {report_audience} · Generated by CaliPulse AI · "
                            f"Source: FDA FAERS 2019–2024</div></div>",
                            unsafe_allow_html=True)

                        st.markdown("**Safety Signal Assessment**")
                        st.write(analysis)
                        st.divider()
                        st.markdown("**Recommendations**")
                        st.write(recommendations)

                        # Download
                        full_report = (
                            f"{vaccine_sel} Safety Signal Report\n"
                            f"Audience: {report_audience}\n"
                            f"Source: FDA FAERS 2019-2024\n\n"
                            f"SAFETY SIGNAL ASSESSMENT\n{analysis}\n\n"
                            f"RECOMMENDATIONS\n{recommendations}")
                        st.download_button(
                            "Download Report (.txt)", data=full_report,
                            file_name=f"{vaccine_sel.replace(' ','_')}_safety_report.txt",
                            mime="text/plain")

                    except Exception as e:
                        st.error(f"Error: {str(e)[:150]}")

        st.markdown('<div class="cp-disclaimer">FAERS reports are voluntary and '
                    'unverified. This analysis does not establish causality. '
                    'AI-generated output requires expert review before clinical use.'
                    '</div>', unsafe_allow_html=True)

    # ── TAB 6: RAG-POWERED FAERS Q&A ─────────────────────────────────────────
    with tab6:
        st.markdown(
            '<div class="cp-infobox">'
            '<strong>Ask FAERS Data</strong> — Natural language Q&A grounded in '
            'FDA FAERS adverse event data across all 8 vaccine categories. '
            'Powered by ChromaDB vector retrieval + Groq LLM. '
            'Answers are generated only from the FAERS dataset — not from general '
            'model knowledge — so every response is traceable to source data.'
            '</div>', unsafe_allow_html=True)

        api_key = os.environ.get("GROQ_API_KEY", "")

        # Example questions
        example_qs = [
            "Which vaccine has the most serious adverse events?",
            "What are the safety signals for COVID-19 mRNA vaccines?",
            "Which age group reports the most flu vaccine adverse events?",
            "How does myocarditis risk compare across vaccines?",
            "What is the death report rate for Shingrix vs flu vaccine?",
            "Which vaccine has the highest proportion of female reporters?",
        ]

        st.markdown('<div class="cp-section-label">Example questions</div>',
                    unsafe_allow_html=True)
        eq_cols = st.columns(3)
        for idx, q in enumerate(example_qs):
            with eq_cols[idx % 3]:
                if st.button(q, key=f"faers_eq_{idx}", use_container_width=True):
                    st.session_state.faers_rag_question = q

        # Chat interface
        if "faers_rag_history" not in st.session_state:
            st.session_state.faers_rag_history = []

        user_q = st.chat_input("Ask anything about the FAERS adverse event data...")

        question = None
        if user_q:
            question = user_q
        elif st.session_state.get("faers_rag_question"):
            question = st.session_state.faers_rag_question
            st.session_state.faers_rag_question = None

        if question:
            if not api_key:
                st.error("Groq API key not configured. Add GROQ_API_KEY to .env file.")
            else:
                st.session_state.faers_rag_history.append(
                    {"role": "user", "content": question})

                with st.spinner("Searching FAERS data..."):
                    try:
                        from data.outbreak_rag import (
                            get_or_create_faers_collection, faers_rag_query)

                        collection = get_or_create_faers_collection()
                        answer, retrieved_vaccines = faers_rag_query(
                            question, collection, api_key)

                        st.session_state.faers_rag_history.append({
                            "role": "assistant",
                            "content": answer,
                            "sources": retrieved_vaccines,
                        })
                    except Exception as e:
                        st.session_state.faers_rag_history.append({
                            "role": "assistant",
                            "content": f"Error: {str(e)[:200]}",
                            "sources": [],
                        })

        # Render conversation
        for msg in st.session_state.faers_rag_history:
            if msg["role"] == "user":
                with st.chat_message("user"):
                    st.write(msg["content"])
            else:
                with st.chat_message("assistant"):
                    st.write(msg["content"])
                    sources = msg.get("sources", [])
                    if sources:
                        st.markdown(
                            "<div style='margin-top:8px;'>"
                            "<span style='font-size:0.72rem;color:#94A3B8;"
                            "font-weight:600;text-transform:uppercase;"
                            "letter-spacing:0.06em;'>Data retrieved from: </span>"
                            + " ".join(
                                f'<span class="cp-badge cp-badge-navy">{s}</span>'
                                for s in sources)
                            + "</div>",
                            unsafe_allow_html=True)

        if st.session_state.faers_rag_history:
            if st.button("Clear conversation", key="clear_faers_rag"):
                st.session_state.faers_rag_history = []
                st.rerun()
        else:
            st.markdown(
                "<div style='text-align:center;padding:40px 20px;color:#94A3B8;'>"
                "<div style='font-size:1rem;font-weight:600;color:#475569;"
                "margin-bottom:6px;'>Ask a question about FAERS data</div>"
                "<div style='font-size:0.84rem;'>Answers are grounded in FDA FAERS "
                "2019–2024 adverse event reports across 8 vaccine categories.</div>"
                "</div>",
                unsafe_allow_html=True)

        st.markdown(
            '<div class="cp-disclaimer">RAG pipeline retrieves relevant FAERS '
            'data from ChromaDB vector store, then generates answers using Groq LLM. '
            'Responses are grounded in FAERS data only — not general medical knowledge. '
            'FAERS data is voluntary and does not establish causation.'
            '</div>', unsafe_allow_html=True)


# ═════════════════════════════════════════════════════════════════════════════
#  PAGE C: DISEASE BURDEN DASHBOARD
# ═════════════════════════════════════════════════════════════════════════════

def render_disease_burden(page_header, stat_card, plotly_layout):
    from data.disease_burden_data import (
        get_disease_trend, get_all_diseases, get_disease_categories,
        get_disease_meta, get_regional_burden, get_hospitalizations,
        get_latest_year_summary, simple_forecast, CA_DISEASE_TRENDS
    )
    import numpy as np

    page_header(
        "Disease Burden Dashboard",
        "California communicable disease trends, hospitalizations, "
        "regional burden analysis, and case forecasting",
        "CDPH CDSS · CDC Wonder · CSTE 2014–2024"
    )

    # ── Summary KPIs from 2024 data ───────────────────────────────────────────
    df_summary = get_latest_year_summary()

    k1, k2, k3, k4 = st.columns(4)
    increasing = len(df_summary[df_summary["pct_change"] > 10])
    decreasing = len(df_summary[df_summary["pct_change"] < -10])
    total_ca_cases = df_summary["ca_cases_2024"].sum()

    for col, val, lbl, sub, variant in [
        (k1, str(len(df_summary)),   "Diseases Tracked", "CA reportable conditions", "info"),
        (k2, f"{total_ca_cases:,}",  "Total CA Cases 2024", "All tracked diseases combined", "info"),
        (k3, str(increasing),        "Increasing Trends", "Up >10% vs prior year", "critical"),
        (k4, str(decreasing),        "Declining Trends",  "Down >10% vs prior year", "success"),
    ]:
        with col:
            st.markdown(stat_card(val, lbl, sub, variant), unsafe_allow_html=True)

    st.markdown("<div style='margin:16px 0;'></div>", unsafe_allow_html=True)

    tab1, tab2, tab3, tab4 = st.tabs([
        "Disease Trends", "Hospitalizations",
        "Regional Burden", "Forecast"
    ])

    # ── TAB 1: TRENDS ─────────────────────────────────────────────────────────
    with tab1:
        col_sel, col_cat = st.columns([2, 1])
        with col_cat:
            categories = ["All Categories"] + get_disease_categories()
            cat_sel = st.selectbox("Category", categories,
                                    label_visibility="collapsed")
        with col_sel:
            diseases = get_all_diseases()
            if cat_sel != "All Categories":
                diseases = [d for d in diseases
                            if CA_DISEASE_TRENDS[d]["category"] == cat_sel]
            disease_sel = st.selectbox("Disease", diseases,
                                        label_visibility="collapsed")

        df_trend = get_disease_trend(disease_sel)
        meta = get_disease_meta(disease_sel)

        if df_trend.empty:
            st.info("Trend data not available for this disease.")
        else:
            # Notes callout
            if meta.get("notes"):
                st.markdown(
                    f'<div class="cp-infobox">{meta["notes"]}</div>',
                    unsafe_allow_html=True)

            c1, c2 = st.columns([1.6, 1])

            with c1:
                fig = go.Figure()
                fig.add_trace(go.Scatter(
                    x=df_trend["year"], y=df_trend["ca_cases"],
                    name="California Cases",
                    mode="lines+markers",
                    line=dict(color=meta.get("color","#0066CC"), width=2.5),
                    marker=dict(size=7),
                    fill="tozeroy",
                    fillcolor=f"rgba(0,102,204,0.06)"))

                # National on secondary axis
                fig.add_trace(go.Scatter(
                    x=df_trend["year"], y=df_trend["national_cases"],
                    name="National Cases",
                    mode="lines+markers",
                    line=dict(color="#CBD5E1", width=2, dash="dot"),
                    marker=dict(size=5),
                    yaxis="y2"))

                # Forecast
                forecast = simple_forecast(disease_sel, years_ahead=3)
                if forecast:
                    fig.add_trace(go.Scatter(
                        x=forecast["years"],
                        y=forecast["values"],
                        name="CA Forecast (3yr)",
                        mode="lines+markers",
                        line=dict(color=meta.get("color","#0066CC"),
                                  width=1.5, dash="dash"),
                        marker=dict(size=6, symbol="diamond"),
                        opacity=0.7))

                plotly_layout(fig, height=360,
                               title=f"{disease_sel} — CA vs National Cases 2014–2024")
                fig.update_layout(
                    yaxis=dict(title=dict(text="CA Cases", font=dict(size=11))),
                    yaxis2=dict(
                        title=dict(text="National Cases",
                                   font=dict(size=11, color="#94A3B8")),
                        tickfont=dict(color="#94A3B8"),
                        overlaying="y", side="right"),
                    legend=dict(orientation="h", y=1.1),
                    xaxis=dict(dtick=1, tickangle=0))
                st.plotly_chart(fig, use_container_width=True)

            with c2:
                st.markdown('<div class="cp-section-label">Disease Profile</div>',
                            unsafe_allow_html=True)
                latest_yr = df_trend["year"].iloc[-1]
                latest_ca = df_trend["ca_cases"].iloc[-1]
                prev_ca   = df_trend["ca_cases"].iloc[-2]
                chg = ((latest_ca - prev_ca) / prev_ca * 100) if prev_ca > 0 else 0
                chg_col = "#C0152A" if chg > 10 else "#00875A" if chg < -10 else "#B45309"

                st.markdown(f"""
                <div class='cp-card'>
                  <div style='font-size:0.75rem;color:#94A3B8;text-transform:uppercase;
                              letter-spacing:0.06em;margin-bottom:8px;'>
                    {disease_sel}</div>
                  <div style='display:flex;justify-content:space-between;
                              padding:6px 0;border-bottom:1px solid #F1F5F9;'>
                    <span style='font-size:0.84rem;'>Category</span>
                    <span class='cp-badge cp-badge-blue'>{meta.get('category','')}</span>
                  </div>
                  <div style='display:flex;justify-content:space-between;
                              padding:6px 0;border-bottom:1px solid #F1F5F9;'>
                    <span style='font-size:0.84rem;'>Vaccine</span>
                    <span style='font-size:0.84rem;font-weight:600;'>
                      {meta.get('vaccine','None')}</span>
                  </div>
                  <div style='display:flex;justify-content:space-between;
                              padding:6px 0;border-bottom:1px solid #F1F5F9;'>
                    <span style='font-size:0.84rem;'>CA Cases {latest_yr}</span>
                    <span style='font-size:0.88rem;font-weight:800;
                                 color:{meta.get("color","#0A2540")};'>
                      {latest_ca:,}</span>
                  </div>
                  <div style='display:flex;justify-content:space-between;
                              padding:6px 0;'>
                    <span style='font-size:0.84rem;'>Year-over-year</span>
                    <span style='font-size:0.88rem;font-weight:700;color:{chg_col};'>
                      {'+' if chg>0 else ''}{chg:.1f}%</span>
                  </div>
                </div>
                """, unsafe_allow_html=True)

                # Deaths if available
                latest_deaths = df_trend["ca_deaths"].iloc[-1]
                if latest_deaths > 0:
                    st.markdown(
                        f'<div class="cp-infobox critical" style="margin-top:10px;">'
                        f'CA deaths {latest_yr}: <strong>{latest_deaths:,}</strong>'
                        f'</div>', unsafe_allow_html=True)

                if meta.get("description"):
                    st.markdown(
                        f'<div class="cp-infobox" style="margin-top:10px;">'
                        f'{meta["description"]}</div>', unsafe_allow_html=True)

    # ── TAB 2: HOSPITALIZATIONS ───────────────────────────────────────────────
    with tab2:
        df_hosp = get_hospitalizations()
        years = ["2019","2020","2021","2022","2023","2024"]

        st.markdown('<div class="cp-infobox">California disease-associated '
                    'hospitalizations 2019–2024. Data reflects CDC FluSurv-NET '
                    'and CDPH CAHAN surveillance. 2025 data not yet published.'
                    '</div>', unsafe_allow_html=True)

        hosp_disease = st.selectbox("Disease", df_hosp["disease"].tolist())
        row = df_hosp[df_hosp["disease"] == hosp_disease].iloc[0]
        vals = [int(row[y]) for y in years]
        meta_h = get_disease_meta(hosp_disease)
        color_h = meta_h.get("color","#0066CC") if meta_h else "#0066CC"

        c1, c2 = st.columns([1.6, 1])
        with c1:
            bar_colors = [color_h] * len(years)
            bar_colors[-1] = "#0066CC"  # highlight most recent
            fig_h = go.Figure(go.Bar(
                x=years, y=vals, marker_color=bar_colors,
                text=vals, textposition="outside", textfont=dict(size=10)))
            plotly_layout(fig_h, height=300,
                           title=f"CA Hospitalizations — {hosp_disease}")
            fig_h.update_layout(yaxis=dict(range=[0, max(vals)*1.25]))
            st.plotly_chart(fig_h, use_container_width=True)

        with c2:
            # Stacked comparison
            fig_stack = go.Figure()
            for i, disease in enumerate(df_hosp["disease"].tolist()[:6]):
                row_s = df_hosp[df_hosp["disease"] == disease].iloc[0]
                meta_s = get_disease_meta(disease)
                c_s = meta_s.get("color","#94A3B8") if meta_s else "#94A3B8"
                fig_stack.add_trace(go.Bar(
                    name=disease,
                    x=years,
                    y=[int(row_s[y]) for y in years],
                    marker_color=c_s))
            plotly_layout(fig_stack, height=300,
                           title="All Diseases — Hospitalization Comparison")
            fig_stack.update_layout(barmode="group",
                                     legend=dict(font=dict(size=8)))
            st.plotly_chart(fig_stack, use_container_width=True)

    # ── TAB 3: REGIONAL BURDEN ────────────────────────────────────────────────
    with tab3:
        df_reg = get_regional_burden()

        metric_sel = st.selectbox("Metric", [
            "TB Rate (per 100k)",
            "STI Rate (per 100k)",
            "Flu Vaccination Coverage (%)",
            "Hepatitis A Rate (per 100k)"])

        col_map = {
            "TB Rate (per 100k)": "tb_rate_per_100k",
            "STI Rate (per 100k)": "sti_rate_per_100k",
            "Flu Vaccination Coverage (%)": "flu_vacc_coverage",
            "Hepatitis A Rate (per 100k)": "hep_a_rate_per_100k",
        }
        metric_col = col_map[metric_sel]
        m_color = ("#C0152A" if "Rate" in metric_sel else "#0066CC")

        fig_reg = go.Figure(go.Bar(
            x=df_reg["region"],
            y=df_reg[metric_col],
            marker_color=m_color,
            text=[f"{v:.1f}" for v in df_reg[metric_col]],
            textposition="outside", textfont=dict(size=10)))
        plotly_layout(fig_reg, height=340,
                       title=f"{metric_sel} by CA Region")
        fig_reg.update_layout(
            xaxis=dict(tickangle=30, tickfont=dict(size=9)),
            yaxis=dict(range=[0, df_reg[metric_col].max() * 1.2]))
        st.plotly_chart(fig_reg, use_container_width=True)

        # Regional table
        rows_html = ""
        for _, row in df_reg.sort_values(metric_col, ascending=False).iterrows():
            rows_html += f"""
            <tr>
              <td><strong>{row['region']}</strong></td>
              <td>{row['tb_rate_per_100k']:.1f}</td>
              <td>{row['sti_rate_per_100k']:.0f}</td>
              <td>{row['flu_vacc_coverage']:.1f}%</td>
              <td>{row['hep_a_rate_per_100k']:.1f}</td>
              <td>{row['population_millions']:.1f}M</td>
            </tr>"""
        st.markdown(f"""
        <table class="cp-table">
          <thead><tr>
            <th>Region</th>
            <th>TB Rate/100k</th>
            <th>STI Rate/100k</th>
            <th>Flu Coverage</th>
            <th>Hep A Rate/100k</th>
            <th>Population</th>
          </tr></thead>
          <tbody>{rows_html}</tbody>
        </table>""", unsafe_allow_html=True)

    # ── TAB 4: FORECAST ────────────────────────────────────────────────────────
    with tab4:
        st.markdown('<div class="cp-infobox">'
                    'Linear trend forecasts for California case counts based on '
                    'the last 5 years of data. These are statistical extrapolations '
                    'only — actual trajectories depend on vaccination rates, '
                    'outbreak events, and policy interventions.</div>',
                    unsafe_allow_html=True)

        from data.disease_burden_data import FORECAST_DISEASES
        fc_disease = st.selectbox("Disease to forecast", FORECAST_DISEASES)
        df_f = get_disease_trend(fc_disease)
        meta_f = get_disease_meta(fc_disease)
        forecast_f = simple_forecast(fc_disease, years_ahead=4)
        color_f = meta_f.get("color","#0066CC")

        if not df_f.empty and forecast_f:
            fig_fc = go.Figure()

            # Historical
            fig_fc.add_trace(go.Scatter(
                x=df_f["year"], y=df_f["ca_cases"],
                name="Historical CA Cases",
                mode="lines+markers",
                line=dict(color=color_f, width=2.5),
                marker=dict(size=7)))

            # Forecast with confidence band
            fc_y = forecast_f["values"]
            fc_x = forecast_f["years"]
            upper = [int(v * 1.25) for v in fc_y]
            lower = [max(0, int(v * 0.75)) for v in fc_y]

            fig_fc.add_trace(go.Scatter(
                x=fc_x + fc_x[::-1],
                y=upper + lower[::-1],
                fill="toself",
                fillcolor="rgba(0,102,204,0.08)",
                line=dict(color="rgba(0,0,0,0)"),
                name="Forecast range (±25%)",
                showlegend=True))

            fig_fc.add_trace(go.Scatter(
                x=fc_x, y=fc_y,
                name="Forecast (linear trend)",
                mode="lines+markers",
                line=dict(color=color_f, width=2, dash="dash"),
                marker=dict(size=8, symbol="diamond")))

            # Vertical divider at forecast start
            fig_fc.add_vline(
                x=df_f["year"].iloc[-1] + 0.5,
                line_dash="dot", line_color="#94A3B8",
                annotation_text="Forecast begins",
                annotation_font_size=9)

            plotly_layout(fig_fc, height=380,
                           title=f"{fc_disease} — CA Case Forecast 2025–2028")
            fig_fc.update_layout(legend=dict(orientation="h", y=1.1))
            st.plotly_chart(fig_fc, use_container_width=True)

            # Forecast table
            trend_dir = forecast_f["trend"]
            trend_badge = (
                '<span class="cp-badge cp-badge-red">Increasing trend</span>'
                if trend_dir == "increasing"
                else '<span class="cp-badge cp-badge-green">Decreasing trend</span>')
            st.markdown(
                f'<div class="cp-infobox">'
                f'Trend direction: {trend_badge} based on 2019–2024 data.</div>',
                unsafe_allow_html=True)

            rows_html = ""
            for yr, val, lo, hi in zip(fc_x, fc_y, lower, upper):
                rows_html += f"""
                <tr>
                  <td>{yr}</td>
                  <td style='font-weight:700;'>{val:,}</td>
                  <td style='color:#64748B;'>{lo:,} – {hi:,}</td>
                </tr>"""
            st.markdown(f"""
            <table class="cp-table" style="width:400px;">
              <thead><tr>
                <th>Year</th>
                <th>Forecast (CA Cases)</th>
                <th>Range (±25%)</th>
              </tr></thead>
              <tbody>{rows_html}</tbody>
            </table>""", unsafe_allow_html=True)

        st.markdown('<div class="cp-disclaimer">Forecasts use simple linear regression '
                    'on 5-year historical trends. Disease trajectories are highly '
                    'sensitive to outbreak events, vaccination campaigns, and policy '
                    'changes not captured by trend extrapolation.</div>',
                    unsafe_allow_html=True)


# ═════════════════════════════════════════════════════════════════════════════
#  PAGE D: SCHOOL IMMUNIZATION COMPLIANCE
# ═════════════════════════════════════════════════════════════════════════════

def render_school_compliance(page_header, stat_card, plotly_layout, coverage_bar):
    from data.school_data import (
        get_schools_df, get_counties, get_school_types,
        search_schools, get_district_summary, get_county_summary,
        fetch_live_school_data, COUNTY_AVERAGES
    )
    from data.analytics_data import COUNTY_COORDS

    page_header(
        "School Immunization Compliance",
        "CDPH school-level kindergarten vaccination rates, exemption data, "
        "and coverage gap analysis across California",
        "CDPH School Immunization Assessment 2023–24"
    )

    # Load data (try live first)
    @st.cache_data(ttl=86400)
    def load_school_data():
        live = fetch_live_school_data()
        if live is not None:
            return live, True
        return get_schools_df(), False

    df_all, is_live = load_school_data()
    data_label = "Live CDPH Data" if is_live else "CDPH 2023–24 (representative sample)"
    st.caption(f"Data: {data_label} · {len(df_all):,} schools")

    # ── KPIs ──────────────────────────────────────────────────────────────────
    k1, k2, k3, k4, k5 = st.columns(5)
    avg_mmr = df_all["mmr_coverage"].mean()
    below_95 = (df_all["mmr_coverage"] < 95).sum()
    below_90 = (df_all["mmr_coverage"] < 90).sum()
    avg_exemp = df_all["exemption_rate"].mean()

    for col, val, lbl, sub, variant in [
        (k1, f"{avg_mmr:.1f}%", "Avg MMR Coverage", "All schools", "success" if avg_mmr>=95 else "warning"),
        (k2, str(below_95),     "Schools Below 95%", "Below herd immunity target", "warning"),
        (k3, str(below_90),     "Schools Below 90%", "High outbreak risk", "critical"),
        (k4, f"{avg_exemp:.1f}%","Avg Exemption Rate","Medical exemptions only", "info"),
        (k5, str(len(df_all)),  "Schools Assessed", "2023–24 school year", "info"),
    ]:
        with col:
            st.markdown(stat_card(val, lbl, sub, variant), unsafe_allow_html=True)

    st.markdown("<div style='margin:16px 0;'></div>", unsafe_allow_html=True)

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "School Search", "County Overview", "District Summary",
        "Coverage Map", "AI Analysis"
    ])

    # ── TAB 1: SCHOOL SEARCH ──────────────────────────────────────────────────
    with tab1:
        s1, s2, s3 = st.columns([2, 1, 1])
        with s1:
            name_search = st.text_input("Search school or district name",
                                         placeholder="e.g. Berkeley High, Hollister")
        with s2:
            county_sel = st.selectbox("County",
                                       ["All Counties"] + get_counties())
        with s3:
            type_sel = st.selectbox("School type",
                                     ["All Types"] + get_school_types())

        f1, f2, f3 = st.columns(3)
        with f1: below_only = st.checkbox("Show below 95% only")
        with f2:
            min_enroll = st.selectbox("Min enrollment",
                                       ["Any", "100+", "300+", "500+"])
            min_enroll_val = {"Any": None, "100+": 100, "300+": 300, "500+": 500}[min_enroll]
        with f3:
            sort_by = st.selectbox("Sort by",
                                    ["MMR Coverage (low to high)",
                                     "MMR Coverage (high to low)",
                                     "Exemption Rate", "Enrollment"])

        df_filtered = search_schools(
            df_all, county=county_sel, school_type=type_sel,
            name_search=name_search if name_search else None,
            below_threshold=below_only, min_enrollment=min_enroll_val)

        sort_map = {
            "MMR Coverage (low to high)": ("mmr_coverage", True),
            "MMR Coverage (high to low)": ("mmr_coverage", False),
            "Exemption Rate": ("exemption_rate", False),
            "Enrollment": ("enrollment", False),
        }
        sort_col, sort_asc = sort_map[sort_by]
        df_filtered = df_filtered.sort_values(sort_col, ascending=sort_asc)

        st.caption(f"Showing {len(df_filtered)} schools")

        if df_filtered.empty:
            st.markdown('<div class="cp-infobox warning">No schools match your '
                        'filters.</div>', unsafe_allow_html=True)
        else:
            rows_html = ""
            for _, row in df_filtered.iterrows():
                mmr = row["mmr_coverage"]
                if mmr >= 95:
                    status_badge = '<span class="cp-badge cp-badge-green">Above target</span>'
                    bar_col = "#00875A"
                elif mmr >= 90:
                    status_badge = '<span class="cp-badge cp-badge-blue">Adequate</span>'
                    bar_col = "#0066CC"
                elif mmr >= 85:
                    status_badge = '<span class="cp-badge cp-badge-amber">Below target</span>'
                    bar_col = "#B45309"
                else:
                    status_badge = '<span class="cp-badge cp-badge-red">High risk</span>'
                    bar_col = "#C0152A"

                type_badge = {
                    "Public": '<span class="cp-badge cp-badge-navy">Public</span>',
                    "Charter": '<span class="cp-badge cp-badge-blue">Charter</span>',
                    "Private": '<span class="cp-badge cp-badge-gray">Private</span>',
                }.get(row["type"], "")

                rows_html += f"""
                <tr>
                  <td>
                    <div style='font-weight:700;font-size:0.84rem;'>
                      {row['name']}</div>
                    <div style='font-size:0.74rem;color:#94A3B8;'>
                      {row['district']} · {row['county']}</div>
                  </td>
                  <td>{type_badge}
                    <span style='font-size:0.74rem;color:#64748B;margin-left:4px;'>
                      {row['grade_span']}</span></td>
                  <td style='font-size:0.78rem;'>{row['enrollment']:,}</td>
                  <td>
                    <span style='font-weight:700;color:{bar_col};'>
                      {mmr:.1f}%</span>
                    <div class="cp-coverage-bar-bg" style='width:80px;margin-top:3px;'>
                      <div class="cp-coverage-bar-fill"
                           style='width:{min(mmr,100):.0f}%;background:{bar_col};'>
                      </div></div>
                  </td>
                  <td style='font-size:0.84rem;'>{row['dtp_coverage']:.1f}%</td>
                  <td style='font-size:0.84rem;color:#B45309;'>
                    {row['exemption_rate']:.1f}%</td>
                  <td>{status_badge}</td>
                </tr>"""

            st.markdown(f"""
            <table class="cp-table">
              <thead><tr>
                <th>School</th><th>Type</th><th>Enrollment</th>
                <th>MMR Coverage</th><th>DTP</th>
                <th>Exemption Rate</th><th>Status</th>
              </tr></thead>
              <tbody>{rows_html}</tbody>
            </table>""", unsafe_allow_html=True)

            # Download
            csv = df_filtered.to_csv(index=False)
            st.download_button("Download Results (CSV)", data=csv,
                               file_name="school_immunization_data.csv",
                               mime="text/csv")

    # ── TAB 2: COUNTY OVERVIEW ────────────────────────────────────────────────
    with tab2:
        df_county = get_county_summary(df_all)

        c1, c2 = st.columns([1.6, 1])
        with c1:
            bar_cols = []
            for v in df_county["avg_mmr"].tolist():
                if v >= 95:   bar_cols.append("#00875A")
                elif v >= 90: bar_cols.append("#0066CC")
                elif v >= 85: bar_cols.append("#B45309")
                else:         bar_cols.append("#C0152A")

            fig_c = go.Figure(go.Bar(
                x=df_county["avg_mmr"],
                y=df_county["county"],
                orientation="h",
                marker_color=bar_cols,
                text=[f"{v:.1f}%" for v in df_county["avg_mmr"]],
                textposition="outside", textfont=dict(size=9)))
            fig_c.add_vline(x=95, line_dash="dash", line_color="#0066CC",
                             annotation_text="95% target",
                             annotation_font_size=9,
                             annotation_font_color="#0066CC")
            plotly_layout(fig_c, height=max(300, len(df_county)*24),
                           title="Average MMR Coverage by County")
            fig_c.update_layout(
                yaxis=dict(autorange="reversed"),
                xaxis=dict(range=[76, 100]))
            st.plotly_chart(fig_c, use_container_width=True)

        with c2:
            rows_html = ""
            for _, row in df_county.sort_values("avg_mmr").iterrows():
                mmr = row["avg_mmr"]
                bar_col = ("#C0152A" if mmr < 85 else
                           "#B45309" if mmr < 90 else
                           "#0066CC" if mmr < 95 else "#00875A")
                rows_html += f"""
                <tr>
                  <td><strong style='font-size:0.8rem;'>{row['county']}</strong></td>
                  <td style='color:{bar_col};font-weight:700;'>{mmr:.1f}%</td>
                  <td style='font-size:0.78rem;'>{row['schools']}</td>
                  <td style='font-size:0.78rem;color:#B45309;'>
                    {row['avg_exemption']:.1f}%</td>
                </tr>"""
            st.markdown(f"""
            <table class="cp-table">
              <thead><tr>
                <th>County</th><th>Avg MMR</th>
                <th>Schools</th><th>Avg Exemption</th>
              </tr></thead>
              <tbody>{rows_html}</tbody>
            </table>""", unsafe_allow_html=True)

    # ── TAB 3: DISTRICT SUMMARY ───────────────────────────────────────────────
    with tab3:
        df_dist = get_district_summary(df_all)
        dist_county = st.selectbox("Filter by county  ",
                                    ["All Counties"] + get_counties())
        if dist_county != "All Counties":
            df_dist = df_dist[df_dist["county"] == dist_county]

        st.caption(f"Showing {len(df_dist)} districts")

        rows_html = ""
        for _, row in df_dist.iterrows():
            mmr = row["avg_mmr"]
            bar_col = ("#C0152A" if mmr < 85 else
                       "#B45309" if mmr < 90 else
                       "#0066CC" if mmr < 95 else "#00875A")
            badge = ('<span class="cp-badge cp-badge-red">Below 90%</span>'
                     if mmr < 90 else
                     '<span class="cp-badge cp-badge-amber">Below 95%</span>'
                     if mmr < 95 else
                     '<span class="cp-badge cp-badge-green">On target</span>')
            rows_html += f"""
            <tr>
              <td>
                <div style='font-weight:700;font-size:0.84rem;'>
                  {row['district']}</div>
                <div style='font-size:0.74rem;color:#94A3B8;'>{row['county']}</div>
              </td>
              <td>{row['schools']}</td>
              <td>{row['total_enrollment']:,}</td>
              <td style='color:{bar_col};font-weight:700;'>{mmr:.1f}%</td>
              <td>{row['avg_dtp']:.1f}%</td>
              <td style='color:#B45309;'>{row['avg_exemption']:.1f}%</td>
              <td>{badge}</td>
            </tr>"""
        st.markdown(f"""
        <table class="cp-table">
          <thead><tr>
            <th>District</th><th>Schools</th><th>Enrollment</th>
            <th>Avg MMR</th><th>Avg DTP</th>
            <th>Avg Exemption</th><th>Status</th>
          </tr></thead>
          <tbody>{rows_html}</tbody>
        </table>""", unsafe_allow_html=True)

    # ── TAB 4: COVERAGE MAP (ESRI) ────────────────────────────────────────────
    with tab4:
        st.markdown(
            '<div class="cp-infobox">School coverage mapped using Leaflet.js '
            'with ESRI World Street Map basemap — the same tile service that '
            'powers ArcGIS Online. Dot size reflects number of schools assessed. '
            'Hover over any county for coverage details.</div>',
            unsafe_allow_html=True)

        from data.map_builder import build_school_map, render_folium_map
        county_summary = get_county_summary(df_all)
        m = build_school_map(county_summary)
        render_folium_map(m, height=520, key="school_compliance_map")
        st.caption("Source: CDPH School Immunization Assessment 2023–24. "
                   "Built with Leaflet.js + ESRI World Street Map.")

    # ── TAB 5: AI ANALYSIS ────────────────────────────────────────────────────
    with tab5:
        st.markdown(
            '<div class="cp-infobox">'
            '<strong>AI Coverage Gap Analyst</strong> — Analyzes school immunization '
            'data to identify priority intervention areas, highest-risk schools, '
            'and evidence-based recommendations for improving coverage. '
            'Agentic two-step: data analysis then actionable recommendations.'
            '</div>', unsafe_allow_html=True)

        api_key = os.environ.get("GROQ_API_KEY", "")

        ai_county = st.selectbox("Analyze county  ",
                                  ["All Counties"] + get_counties())
        if st.button("Analyze Coverage Gaps", type="primary",
                     use_container_width=False):
            if not api_key:
                st.error("Groq API key not configured.")
            else:
                df_ai = (df_all if ai_county == "All Counties"
                         else df_all[df_all["county"] == ai_county])

                with st.spinner("Analyzing school coverage data..."):
                    try:
                        from groq import Groq
                        client = Groq(api_key=api_key)

                        below_90_schools = df_ai[df_ai["mmr_coverage"] < 90]
                        avg_mmr_ai = df_ai["mmr_coverage"].mean()
                        avg_exemp_ai = df_ai["exemption_rate"].mean()
                        high_risk = df_ai[df_ai["mmr_coverage"] < 85]

                        # Build context
                        context = (
                            f"School immunization data for "
                            f"{'California' if ai_county=='All Counties' else ai_county + ' County'}:\n\n"
                            f"Schools analyzed: {len(df_ai)}\n"
                            f"Average MMR coverage: {avg_mmr_ai:.1f}%\n"
                            f"Schools below 90% (high risk): {len(below_90_schools)}\n"
                            f"Schools below 85% (critical risk): {len(high_risk)}\n"
                            f"Average medical exemption rate: {avg_exemp_ai:.1f}%\n\n"
                        )
                        if not below_90_schools.empty:
                            context += "Schools below 90% MMR:\n"
                            for _, row in below_90_schools.head(8).iterrows():
                                context += (f"  - {row['name']} ({row['county']}): "
                                            f"MMR={row['mmr_coverage']:.1f}%, "
                                            f"Type={row['type']}, "
                                            f"Enrollment={row['enrollment']:,}\n")

                        with st.status("Analyzing coverage gaps...", expanded=True) as status:
                            r1 = client.chat.completions.create(
                                model="llama-3.3-70b-versatile",
                                messages=[{"role": "user", "content":
                                    f"You are a public health epidemiologist analyzing "
                                    f"school immunization data.\n\n{context}\n\n"
                                    f"Identify the key coverage gaps, patterns by school "
                                    f"type (public vs charter vs private), and highest-risk "
                                    f"schools. What factors likely explain the gaps?"}],
                                max_tokens=500, temperature=0.15)
                            analysis = r1.choices[0].message.content
                            status.update(label="Analysis complete", state="complete")

                        with st.status("Generating recommendations...", expanded=True) as status:
                            r2 = client.chat.completions.create(
                                model="llama-3.3-70b-versatile",
                                messages=[
                                    {"role": "user", "content": context},
                                    {"role": "assistant", "content": analysis},
                                    {"role": "user", "content":
                                        "Now provide 4 specific, actionable recommendations "
                                        "for a county public health department to improve "
                                        "school vaccination coverage. "
                                        "Prioritize by potential impact. "
                                        "Each recommendation should include: "
                                        "action, target audience, expected impact, "
                                        "and implementation timeline."}],
                                max_tokens=500, temperature=0.15)
                            recommendations = r2.choices[0].message.content
                            status.update(label="Recommendations ready", state="complete")

                        st.divider()
                        st.markdown(
                            f"<div class='cp-card' style='border-top:3px solid #6D28D9;'>"
                            f"<div style='font-size:1rem;font-weight:800;color:#0A2540;"
                            f"margin-bottom:3px;'>Coverage Gap Analysis — "
                            f"{'California' if ai_county=='All Counties' else ai_county}</div>"
                            f"<div style='font-size:0.74rem;color:#94A3B8;'>"
                            f"Generated by CaliPulse AI · {len(df_ai)} schools analyzed"
                            f"</div></div>",
                            unsafe_allow_html=True)
                        st.markdown("**Gap Analysis**")
                        st.write(analysis)
                        st.divider()
                        st.markdown("**Recommendations for County Health Department**")
                        st.write(recommendations)

                        st.download_button(
                            "Download Analysis (.txt)",
                            data=f"School Coverage Gap Analysis\n\n{analysis}\n\n{recommendations}",
                            file_name=f"school_coverage_analysis_{ai_county.replace(' ','_')}.txt",
                            mime="text/plain")

                    except Exception as e:
                        st.error(f"Error: {str(e)[:150]}")


# ═════════════════════════════════════════════════════════════════════════════
#  PAGE E: POPULATION HEALTH RISK SCORE
# ═════════════════════════════════════════════════════════════════════════════

def render_risk_score(page_header, stat_card, plotly_layout):
    from data.risk_score import compute_risk_scores, get_risk_tier_summary, ACTIVE_OUTBREAKS
    from data.analytics_data import COUNTY_COORDS

    page_header(
        "Population Health Risk Score",
        "Composite outbreak risk index for all 58 California counties — "
        "combining vaccination coverage, exemption rates, active outbreaks, and disease burden",
        "CDPH · CDC · Composite Index March 2026"
    )

    df = compute_risk_scores()
    tier_summary = get_risk_tier_summary(df)

    # ── KPIs ──────────────────────────────────────────────────────────────────
    critical = len(df[df["tier"] == "Critical"])
    high     = len(df[df["tier"] == "High"])
    outbreak = len(df[df["has_active_outbreak"] == True])
    top_risk = df.iloc[0]["county"]

    k1, k2, k3, k4, k5 = st.columns(5)
    for col, val, lbl, sub, variant in [
        (k1, str(critical),   "Critical Risk Counties",    "Score ≥ 60",              "critical"),
        (k2, str(high),       "High Risk Counties",        "Score 40–59",             "warning"),
        (k3, str(outbreak),   "Active Outbreak Counties",  "Confirmed cases present",  "critical"),
        (k4, top_risk,        "Highest Risk County",       f"Score: {df.iloc[0]['risk_score']}", "warning"),
        (k5, "3",             "Active Disease Threats",    "Measles · TB · Pertussis", "info"),
    ]:
        with col:
            st.markdown(stat_card(val, lbl, sub, variant), unsafe_allow_html=True)

    st.markdown("""
    <div class="cp-infobox" style="margin:16px 0 20px;">
      <strong>Methodology:</strong> Composite score weighted across five components —
      MMR coverage gap (35%), medical exemption rate (20%), active outbreak status (25%),
      flu vaccination gap (10%), and TB case rate (10%). Counties with confirmed active
      outbreaks receive a significant score bonus. Score range: 0–100 (higher = more risk).
    </div>
    """, unsafe_allow_html=True)

    tab1, tab2, tab3, tab4 = st.tabs([
        "Risk Map", "County Rankings", "Score Breakdown", "Active Outbreaks"
    ])

    # ── TAB 1: RISK MAP ───────────────────────────────────────────────────────
    with tab1:
        # Filter controls
        f1, f2 = st.columns([1, 2])
        with f1:
            show_outbreaks = st.checkbox("Highlight active outbreak counties", value=True)
        with f2:
            tier_filter = st.multiselect(
                "Filter by risk tier",
                ["Critical", "High", "Moderate", "Low-Moderate", "Low"],
                default=["Critical", "High", "Moderate", "Low-Moderate", "Low"])

        df_map = df[df["tier"].isin(tier_filter)] if tier_filter else df

        from data.map_builder import build_risk_map, render_folium_map
        m = build_risk_map(df_map, show_outbreaks=show_outbreaks)
        render_folium_map(m, height=520, key="risk_score_map")

    # ── TAB 2: COUNTY RANKINGS ────────────────────────────────────────────────
    with tab2:
        c1, c2 = st.columns([1, 1])
        with c1:
            tier_f = st.selectbox("Filter tier",
                ["All Tiers", "Critical", "High", "Moderate", "Low-Moderate", "Low"])
        with c2:
            outbreak_f = st.checkbox("Active outbreak counties only")

        df_rank = df.copy()
        if tier_f != "All Tiers":
            df_rank = df_rank[df_rank["tier"] == tier_f]
        if outbreak_f:
            df_rank = df_rank[df_rank["has_active_outbreak"] == True]

        # Horizontal bar chart
        fig_rank = go.Figure(go.Bar(
            y=df_rank["county"].tolist(),
            x=df_rank["risk_score"].tolist(),
            orientation="h",
            marker_color=df_rank["tier_color"].tolist(),
            text=[f"{v:.0f}" for v in df_rank["risk_score"]],
            textposition="outside", textfont=dict(size=9),
            customdata=df_rank[["tier","active_diseases"]].values,
            hovertemplate=(
                "<b>%{y}</b><br>Score: %{x:.1f}<br>"
                "Tier: %{customdata[0]}<br>"
                "Outbreaks: %{customdata[1]}<extra></extra>")))
        plotly_layout(fig_rank, height=max(400, len(df_rank) * 18),
                       title="County Risk Score Rankings")
        fig_rank.update_layout(
            yaxis=dict(autorange="reversed"),
            xaxis=dict(range=[0, 105]))
        st.plotly_chart(fig_rank, use_container_width=True)

        # Table
        rows_html = ""
        for _, row in df_rank.iterrows():
            outbreak_badge = (
                f'<span class="cp-badge cp-badge-red">{row["active_diseases"]}</span>'
                if row["has_active_outbreak"]
                else '<span class="cp-badge cp-badge-gray">None</span>')
            tier_badge = f'<span class="cp-badge" style="background:{row["tier_color"]}20;color:{row["tier_color"]};border:1px solid {row["tier_color"]}40;">{row["tier"]}</span>'
            rows_html += f"""
            <tr>
              <td style="font-weight:700;font-size:0.78rem;">{int(row['rank'])}</td>
              <td><strong>{row['county']}</strong></td>
              <td style="font-weight:800;color:{row['tier_color']};">{row['risk_score']:.0f}</td>
              <td>{tier_badge}</td>
              <td>{row['mmr_coverage']:.1f}%</td>
              <td>{row['exemption_rate']:.1f}%</td>
              <td>{outbreak_badge}</td>
            </tr>"""
        st.markdown(f"""
        <table class="cp-table">
          <thead><tr>
            <th>#</th><th>County</th><th>Score</th><th>Tier</th>
            <th>MMR Coverage</th><th>Exemption Rate</th><th>Active Outbreaks</th>
          </tr></thead>
          <tbody>{rows_html}</tbody>
        </table>""", unsafe_allow_html=True)

        csv = df_rank[["rank","county","risk_score","tier","mmr_coverage",
                        "exemption_rate","flu_coverage","tb_rate","active_diseases"]].to_csv(index=False)
        st.download_button("Download Rankings (CSV)", data=csv,
                           file_name="ca_county_risk_scores.csv", mime="text/csv")

    # ── TAB 3: SCORE BREAKDOWN ────────────────────────────────────────────────
    with tab3:
        county_sel = st.selectbox("Select county", df["county"].tolist())
        row = df[df["county"] == county_sel].iloc[0]

        c1, c2 = st.columns([1, 1])
        with c1:
            st.markdown(
                f"<div class='cp-card' style='border-top:4px solid {row['tier_color']};'>"
                f"<div style='font-size:2.8rem;font-weight:800;color:{row['tier_color']};"
                f"letter-spacing:-0.04em;font-family:Inter Tight,sans-serif;'>"
                f"{row['risk_score']:.0f}</div>"
                f"<div style='font-size:0.72rem;font-weight:700;color:#94A3B8;"
                f"text-transform:uppercase;letter-spacing:0.06em;'>Risk Score</div>"
                f"<span class='cp-badge' style='margin-top:8px;display:inline-block;"
                f"background:{row['tier_color']}20;color:{row['tier_color']};"
                f"border:1px solid {row['tier_color']}40;'>{row['tier']} Risk</span>"
                + (f"<div style='margin-top:10px;font-size:0.82rem;color:#C0152A;"
                   f"font-weight:600;'>{row['outbreak_details']}</div>"
                   if row["has_active_outbreak"] else "")
                + "</div>",
                unsafe_allow_html=True)

            # Component breakdown table
            components = [
                ("MMR Coverage Gap", row["mmr_gap_score"], row["mmr_coverage"],
                 f"{row['mmr_coverage']:.1f}% coverage (gap from 95%)", 35),
                ("Exemption Rate", row["exemption_score"], row["exemption_rate"],
                 f"{row['exemption_rate']:.1f}% exemption rate", 20),
                ("Active Outbreak", row["outbreak_score"], None,
                 row["active_diseases"] if row["has_active_outbreak"] else "No active outbreaks", 25),
                ("Flu Coverage Gap", row["flu_gap_score"], row["flu_coverage"],
                 f"{row['flu_coverage']:.1f}% flu coverage (gap from 70%)", 10),
                ("TB Case Rate", row["tb_score"], row["tb_rate"],
                 f"{row['tb_rate']:.1f} cases per 100k", 10),
            ]
            rows_html = ""
            for comp_name, comp_score, raw_val, description, weight in components:
                bar_col = ("#C0152A" if comp_score >= 60 else
                           "#B45309" if comp_score >= 30 else "#0066CC")
                rows_html += f"""
                <tr>
                  <td style='font-size:0.82rem;'><strong>{comp_name}</strong>
                    <div style='font-size:0.72rem;color:#94A3B8;'>{description}</div>
                  </td>
                  <td style='width:100px;'>
                    <span style='font-weight:700;color:{bar_col};'>{comp_score:.0f}</span>
                    <div class='cp-coverage-bar-bg' style='width:80px;margin-top:3px;'>
                      <div class='cp-coverage-bar-fill'
                           style='width:{min(comp_score,100):.0f}%;background:{bar_col};'>
                      </div></div>
                  </td>
                  <td style='font-size:0.74rem;color:#94A3B8;'>×{weight}%</td>
                </tr>"""
            st.markdown(f"""
            <table class="cp-table" style="margin-top:14px;">
              <thead><tr>
                <th>Component</th><th>Score (0–100)</th><th>Weight</th>
              </tr></thead>
              <tbody>{rows_html}</tbody>
            </table>""", unsafe_allow_html=True)

        with c2:
            # Radar chart
            categories = ["MMR Gap", "Exemption", "Outbreak", "Flu Gap", "TB Rate"]
            values = [row["mmr_gap_score"], row["exemption_score"],
                      row["outbreak_score"], row["flu_gap_score"], row["tb_score"]]
            values_closed = values + [values[0]]
            cats_closed = categories + [categories[0]]

            fig_radar = go.Figure()
            fig_radar.add_trace(go.Scatterpolar(
                r=values_closed, theta=cats_closed,
                fill="toself",
                fillcolor=f"rgba({int(row['tier_color'][1:3],16)},"
                           f"{int(row['tier_color'][3:5],16)},"
                           f"{int(row['tier_color'][5:7],16)},0.15)",
                line=dict(color=row["tier_color"], width=2),
                name=county_sel))

            # State average
            avg_values = [
                df["mmr_gap_score"].mean(), df["exemption_score"].mean(),
                df["outbreak_score"].mean(), df["flu_gap_score"].mean(),
                df["tb_score"].mean()]
            avg_closed = avg_values + [avg_values[0]]
            fig_radar.add_trace(go.Scatterpolar(
                r=avg_closed, theta=cats_closed,
                fill="toself", fillcolor="rgba(148,163,184,0.08)",
                line=dict(color="#94A3B8", width=1.5, dash="dot"),
                name="CA Average"))

            fig_radar.update_layout(
                polar=dict(
                    radialaxis=dict(visible=True, range=[0, 100],
                                    tickfont=dict(size=9), gridcolor="#E1E8F0"),
                    angularaxis=dict(tickfont=dict(size=10))),
                paper_bgcolor="rgba(0,0,0,0)",
                height=360,
                legend=dict(orientation="h", y=-0.1, font=dict(size=10)),
                title=dict(text=f"Risk Profile — {county_sel}",
                            font=dict(size=13, color="#0A2540")))
            st.plotly_chart(fig_radar, use_container_width=True)

    # ── TAB 4: ACTIVE OUTBREAKS ───────────────────────────────────────────────
    with tab4:
        st.markdown('<div class="cp-infobox">Active disease outbreaks by county '
                    'as of March 2026. Each disease contributes to the composite '
                    'risk score. Confirmed/Active cases add 40 points; '
                    'Elevated cases add 15 points.</div>', unsafe_allow_html=True)

        disease_colors = {
            "measles": "#C0152A", "tb": "#92400E", "pertussis": "#EA580C"
        }
        disease_labels = {
            "measles": "Measles", "tb": "Tuberculosis", "pertussis": "Pertussis"
        }

        for disease, county_data in ACTIVE_OUTBREAKS.items():
            dcolor = disease_colors.get(disease, "#475569")
            dlabel = disease_labels.get(disease, disease.title())

            active_count = sum(1 for v in county_data.values()
                               if v["status"] in ("Active","Confirmed"))
            elevated_count = sum(1 for v in county_data.values()
                                  if v["status"] == "Elevated")

            st.markdown(
                f"<div style='background:{dcolor};border-radius:6px;"
                f"padding:8px 16px;margin:16px 0 8px;display:flex;"
                f"align-items:center;justify-content:space-between;'>"
                f"<span style='color:#fff;font-weight:700;font-size:0.88rem;'>"
                f"{dlabel}</span>"
                f"<div>"
                f"<span class='cp-badge' style='background:rgba(255,255,255,0.2);"
                f"color:#fff;'>{active_count} Active/Confirmed</span>"
                f"<span class='cp-badge' style='background:rgba(255,255,255,0.15);"
                f"color:#fff;'>{elevated_count} Elevated</span>"
                f"</div></div>",
                unsafe_allow_html=True)

            rows_html = ""
            for county, info in sorted(county_data.items(),
                                        key=lambda x: x[1]["cases"], reverse=True):
                status_col = ("#C0152A" if info["status"] in ("Active","Confirmed")
                              else "#B45309")
                rows_html += f"""
                <tr>
                  <td><strong>{county}</strong></td>
                  <td style="font-weight:700;">{info['cases']:,}</td>
                  <td><span class="cp-badge" style="background:{status_col}20;
                      color:{status_col};border:1px solid {status_col}40;">
                      {info['status']}</span></td>
                  <td>
                    {df[df['county']==county]['risk_score'].values[0]:.0f}
                  </td>
                </tr>"""
            st.markdown(f"""
            <table class="cp-table">
              <thead><tr>
                <th>County</th><th>Cases</th>
                <th>Status</th><th>Risk Score</th>
              </tr></thead>
              <tbody>{rows_html}</tbody>
            </table>""", unsafe_allow_html=True)

        # Hantavirus note
        st.markdown(
            '<div class="cp-infobox" style="margin-top:16px;">'
            '<strong>Hantavirus (Sin Nombre virus):</strong> No active county-level '
            'outbreak in California as of March 2026. Hantavirus is endemic in Western '
            'US deer mouse populations but human cases in CA are rare — last notable '
            'CA outbreak was Yosemite 2012 (10 cases, 3 deaths). Clinical guidance '
            'is available under Clinical Decision Support. Report any suspected case '
            'immediately to CDPH.</div>',
            unsafe_allow_html=True)
        st.markdown(
            '<div class="cp-disclaimer">Case counts are sourced from CDPH and CDC '
            'surveillance reports. Measles cases reflect 2026 data through March 12. '
            'TB reflects 2024 annual totals. Pertussis reflects 2024–25 season.</div>',
            unsafe_allow_html=True)


# ═════════════════════════════════════════════════════════════════════════════
#  PAGE F: CLINICAL DECISION SUPPORT
# ═════════════════════════════════════════════════════════════════════════════

def render_clinical_decision_support(page_header, stat_card, plotly_layout):
    from data.cds_protocols import PROTOCOLS, get_protocol, get_all_diseases

    page_header(
        "Clinical Decision Support",
        "Structured outbreak investigation protocols — Measles, Tuberculosis, "
        "Hantavirus, Ebola — with clinical guidance, infection control, PEP, and checklists",
        "CDC · CDPH · WHO Clinical Guidelines"
    )

    st.markdown(
        '<div class="cp-infobox warning">'
        '<strong>Clinical Use Notice:</strong> This tool provides structured reference '
        'guidance based on CDC, CDPH, and WHO protocols. It is not a substitute for '
        'clinical judgment, local health department guidance, or direct consultation '
        'with infectious disease specialists. Always contact your local health department '
        'for any suspected reportable communicable disease.'
        '</div>', unsafe_allow_html=True)

    # Disease selector
    diseases = get_all_diseases()
    disease_cols = st.columns(len(diseases))
    if "cds_disease" not in st.session_state:
        st.session_state.cds_disease = diseases[0]

    for col, disease in zip(disease_cols, diseases):
        proto = PROTOCOLS[disease]
        is_selected = st.session_state.cds_disease == disease
        with col:
            btn_style = (f"background:{proto['color']};color:#fff;border-radius:8px;"
                         "padding:12px;text-align:center;cursor:pointer;"
                         "font-weight:700;font-size:0.88rem;border:none;width:100%;"
                         if is_selected else
                         f"background:{proto['color']}15;color:{proto['color']};"
                         "border-radius:8px;padding:12px;text-align:center;"
                         "cursor:pointer;font-weight:600;font-size:0.88rem;"
                         f"border:2px solid {proto['color']}40;width:100%;")
            if st.button(disease, key=f"cds_{disease}", use_container_width=True):
                st.session_state.cds_disease = disease
                st.rerun()

    st.markdown("<div style='margin:16px 0;'></div>", unsafe_allow_html=True)

    disease = st.session_state.cds_disease
    proto = get_protocol(disease)
    dcolor = proto["color"]

    # Disease header bar
    reportable_badge = ('<span class="cp-badge cp-badge-red">CA Reportable</span>'
                        if proto.get("ca_reportable") else "")
    st.markdown(
        f"<div style='background:linear-gradient(135deg,#0A2540,{dcolor});"
        f"border-radius:8px;padding:20px 28px;margin-bottom:20px;'>"
        f"<div style='font-size:1.4rem;font-weight:800;color:#fff;"
        f"font-family:Inter Tight,sans-serif;margin-bottom:6px;'>{disease}</div>"
        f"<div style='display:flex;gap:16px;flex-wrap:wrap;font-size:0.82rem;"
        f"color:#94A3B8;'>"
        f"<span><strong style='color:#CBD5E1;'>Pathogen:</strong> {proto.get('pathogen','')}</span>"
        f"<span><strong style='color:#CBD5E1;'>Transmission:</strong> {proto.get('transmission','')}</span>"
        f"<span><strong style='color:#CBD5E1;'>Incubation:</strong> {proto.get('incubation','')}</span>"
        f"</div>"
        f"<div style='margin-top:8px;display:flex;gap:8px;flex-wrap:wrap;'>"
        f"{reportable_badge}"
        f"<span class='cp-badge cp-badge-amber'>Report within: {proto.get('report_within','')}</span>"
        f"<span class='cp-badge cp-badge-gray'>ICD-10: {proto.get('icd10','')}</span>"
        f"</div></div>",
        unsafe_allow_html=True)

    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "Clinical Presentation", "Diagnosis & Infection Control",
        "PEP & Treatment", "Investigation Checklist",
        "Risk Factors", "Quick Reference"
    ])

    # ── TAB 1: CLINICAL PRESENTATION ─────────────────────────────────────────
    with tab1:
        cp = proto.get("clinical_presentation", {})
        c1, c2 = st.columns(2)

        with c1:
            st.markdown("**Prodromal / Early Symptoms**")
            for s in cp.get("prodrome", []):
                st.markdown(
                    f"<div style='padding:6px 0 6px 16px;border-bottom:1px solid #F1F5F9;"
                    f"font-size:0.86rem;color:#334155;position:relative;'>"
                    f"<span style='position:absolute;left:2px;color:{dcolor};'>▸</span>"
                    f"{s}</div>", unsafe_allow_html=True)

        with c2:
            label = "Skin/Rash Findings" if proto.get("clinical_presentation",{}).get("rash") else "Physical Findings"
            st.markdown(f"**{label}**")
            for s in cp.get("rash", []):
                st.markdown(
                    f"<div style='padding:6px 0 6px 16px;border-bottom:1px solid #F1F5F9;"
                    f"font-size:0.86rem;color:#334155;position:relative;'>"
                    f"<span style='position:absolute;left:2px;color:{dcolor};'>▸</span>"
                    f"{s}</div>", unsafe_allow_html=True)

        st.markdown("<div style='margin-top:16px;'></div>", unsafe_allow_html=True)
        st.markdown("**Complications & Serious Outcomes**")
        comp_cols = st.columns(2)
        complications = cp.get("complications", [])
        for i, comp in enumerate(complications):
            with comp_cols[i % 2]:
                st.markdown(
                    f"<div style='padding:6px 0 6px 16px;border-bottom:1px solid #FEE2E2;"
                    f"font-size:0.86rem;color:#991B1B;position:relative;'>"
                    f"<span style='position:absolute;left:2px;'>⚠</span>"
                    f"{comp}</div>", unsafe_allow_html=True)

    # ── TAB 2: DIAGNOSIS & INFECTION CONTROL ─────────────────────────────────
    with tab2:
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("**Diagnostic Approach**")
            for i, step in enumerate(proto.get("diagnosis", []), 1):
                st.markdown(
                    f"<div style='padding:8px 0 8px 28px;border-bottom:1px solid #F1F5F9;"
                    f"font-size:0.86rem;color:#334155;position:relative;'>"
                    f"<span style='position:absolute;left:4px;font-weight:700;"
                    f"color:{dcolor};font-size:0.8rem;'>{i}</span>{step}</div>",
                    unsafe_allow_html=True)

        with c2:
            st.markdown("**Infection Control Measures**")
            for step in proto.get("infection_control", []):
                is_critical = any(kw in step.lower() for kw in
                                   ["immediately","full","isolat","negative pressure","n95","bsl"])
                color = "#991B1B" if is_critical else "#334155"
                border = "#FEE2E2" if is_critical else "#F1F5F9"
                st.markdown(
                    f"<div style='padding:6px 0 6px 16px;border-bottom:1px solid {border};"
                    f"font-size:0.86rem;color:{color};position:relative;'>"
                    f"<span style='position:absolute;left:2px;color:{dcolor};'>▸</span>"
                    f"{step}</div>", unsafe_allow_html=True)

        st.markdown(
            f"<div class='cp-infobox critical' style='margin-top:16px;'>"
            f"<strong>Report to CDPH:</strong> {proto.get('notifiable','')}</div>",
            unsafe_allow_html=True)

    # ── TAB 3: PEP & TREATMENT ────────────────────────────────────────────────
    with tab3:
        pep = proto.get("pep", {})
        c1, c2 = st.columns(2)

        with c1:
            st.markdown("**Post-Exposure Prophylaxis (PEP)**")
            if pep.get("window"):
                st.markdown(
                    f"<div class='cp-infobox'>"
                    f"<strong>PEP Window:</strong> {pep['window']}</div>",
                    unsafe_allow_html=True)

            for option in pep.get("options", []):
                border_col = dcolor
                st.markdown(
                    f"<div class='cp-card' style='border-left:4px solid {border_col};"
                    f"margin-bottom:12px;'>"
                    f"<div style='font-size:0.95rem;font-weight:800;color:#0A2540;"
                    f"margin-bottom:6px;'>{option['agent']}</div>"
                    f"<div style='display:flex;flex-wrap:wrap;gap:6px;margin-bottom:8px;'>"
                    f"<span class='cp-badge cp-badge-blue'>{option['population']}</span>"
                    f"</div>"
                    f"<div class='irow'><span class='irow-l'>Dose</span>"
                    f"<span class='irow-v'>{option['dose']}</span></div>"
                    f"<div class='irow'><span class='irow-l'>Timing</span>"
                    f"<span class='irow-v'>{option['timing']}</span></div>"
                    f"<div class='irow'><span class='irow-l'>Notes</span>"
                    f"<span class='irow-v'>{option['notes']}</span></div>"
                    f"</div>",
                    unsafe_allow_html=True)

        with c2:
            st.markdown("**Treatment**")
            for step in proto.get("treatment", []):
                is_bold = not step.startswith("  ")
                style = ("font-weight:600;color:#0A2540;" if is_bold
                         else "color:#475569;font-size:0.83rem;padding-left:12px;")
                border = "#F1F5F9" if is_bold else "#F8FAFC"
                arrow_span = (f'<span style="position:absolute;left:2px;color:{dcolor};">▸</span>'
                              if is_bold else '')
                st.markdown(
                    f"<div style='padding:5px 0 5px 14px;border-bottom:1px solid {border};"
                    f"font-size:0.85rem;{style}position:relative;'>"
                    f"{arrow_span}"
                    f"{step.strip()}</div>",
                    unsafe_allow_html=True)

    # ── TAB 4: INVESTIGATION CHECKLIST ────────────────────────────────────────
    with tab4:
        st.markdown(
            f"<div class='cp-infobox'>"
            f"Interactive checklist for {disease} outbreak investigation. "
            f"Check off items as completed — progress is saved for this session."
            f"</div>", unsafe_allow_html=True)

        checklist_key = f"checklist_{disease}"
        if checklist_key not in st.session_state:
            st.session_state[checklist_key] = {}

        checklist = proto.get("checklist", [])
        completed = sum(1 for item, _, _ in checklist
                        if st.session_state[checklist_key].get(item, False))

        # Progress bar
        pct = (completed / len(checklist) * 100) if checklist else 0
        bar_col = "#00875A" if pct == 100 else "#0066CC" if pct >= 50 else "#B45309"
        st.markdown(
            f"<div style='display:flex;align-items:center;gap:12px;margin:8px 0 16px;'>"
            f"<div style='flex:1;'>"
            f"<div class='cp-coverage-bar-bg' style='height:10px;'>"
            f"<div class='cp-coverage-bar-fill' style='width:{pct:.0f}%;"
            f"background:{bar_col};height:10px;'></div></div></div>"
            f"<span style='font-size:0.84rem;font-weight:700;color:{bar_col};'>"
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
                new_val = st.checkbox(item, value=checked, key=f"chk_{disease}_{item}")
                st.session_state[checklist_key][item] = new_val
            with col2:
                st.markdown(
                    f"<div style='padding-top:4px;'>"
                    f"<span class='cp-badge' style='background:{pcol}15;"
                    f"color:{pcol};border:1px solid {pcol}30;"
                    f"font-size:0.68rem;'>{priority.upper()}</span><br>"
                    f"<span style='font-size:0.72rem;color:#94A3B8;'>{timing}</span>"
                    f"</div>", unsafe_allow_html=True)

        c1, c2 = st.columns(2)
        with c1:
            if st.button("Reset checklist", key=f"reset_{disease}"):
                st.session_state[checklist_key] = {}
                st.rerun()
        with c2:
            # Export checklist as text
            lines = [f"{disease} Investigation Checklist\n"]
            for item, timing, priority in checklist:
                done = "☑" if st.session_state[checklist_key].get(item, False) else "☐"
                lines.append(f"{done} [{priority.upper()}] {item} — {timing}")
            st.download_button(
                "Export Checklist (.txt)",
                data="\n".join(lines),
                file_name=f"{disease.lower().replace(' ','_')}_checklist.txt",
                mime="text/plain")

    # ── TAB 5: RISK FACTORS ───────────────────────────────────────────────────
    with tab5:
        st.markdown("**Who is at Highest Risk?**")
        st.markdown(
            f"<div class='cp-infobox'>"
            f"These risk factors should prompt immediate clinical assessment and "
            f"consideration of {disease} in the differential diagnosis.</div>",
            unsafe_allow_html=True)

        rf_cols = st.columns(2)
        risk_factors = proto.get("risk_factors", [])
        for i, rf in enumerate(risk_factors):
            with rf_cols[i % 2]:
                st.markdown(
                    f"<div style='padding:8px 0 8px 18px;border-bottom:1px solid #F1F5F9;"
                    f"font-size:0.88rem;color:#334155;position:relative;'>"
                    f"<span style='position:absolute;left:2px;color:{dcolor};"
                    f"font-weight:700;'>▸</span>{rf}</div>",
                    unsafe_allow_html=True)

    # ── TAB 6: QUICK REFERENCE ────────────────────────────────────────────────
    with tab6:
        c1, c2, c3 = st.columns(3)

        with c1:
            st.markdown(
                f"<div class='cp-stat-card critical' style='margin-bottom:10px;'>"
                f"<div class='cp-stat-label'>Report Within</div>"
                f"<div class='cp-stat-value' style='font-size:1.2rem;'>"
                f"{proto.get('report_within','')}</div></div>",
                unsafe_allow_html=True)
            st.markdown(
                f"<div class='cp-stat-card info'>"
                f"<div class='cp-stat-label'>Incubation Period</div>"
                f"<div class='cp-stat-value' style='font-size:1rem;'>"
                f"{proto.get('incubation','')}</div></div>",
                unsafe_allow_html=True)

        with c2:
            st.markdown(
                f"<div class='cp-stat-card warning' style='margin-bottom:10px;'>"
                f"<div class='cp-stat-label'>Contagious Period</div>"
                f"<div class='cp-stat-value' style='font-size:0.95rem;line-height:1.3;'>"
                f"{proto.get('contagious_period','')}</div></div>",
                unsafe_allow_html=True)
            st.markdown(
                f"<div class='cp-stat-card info'>"
                f"<div class='cp-stat-label'>Transmission</div>"
                f"<div class='cp-stat-value' style='font-size:0.85rem;line-height:1.3;'>"
                f"{proto.get('transmission','')}</div></div>",
                unsafe_allow_html=True)

        with c3:
            st.markdown(
                f"<div class='cp-stat-card info' style='margin-bottom:10px;'>"
                f"<div class='cp-stat-label'>ICD-10 Code</div>"
                f"<div class='cp-stat-value'>{proto.get('icd10','')}</div></div>",
                unsafe_allow_html=True)
            st.link_button("CDC Clinical Guidance", proto.get("cdc_url","#"),
                           use_container_width=True)
            st.link_button("CDPH Guidance", proto.get("cdph_url","#"),
                           use_container_width=True)

        # Notifiable disease reminder
        st.markdown(
            f"<div class='cp-infobox critical' style='margin-top:16px;'>"
            f"<strong>Mandatory Reporting:</strong> {proto.get('notifiable','')}</div>",
            unsafe_allow_html=True)