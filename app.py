import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

# ── PAGE CONFIG ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="LUCCI Dashboard",
    page_icon=":wine_glass:",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── BRAND PALETTE ────────────────────────────────────────────────────────────
RED = "#8B1A1A"
RED_MID = "#A52020"
RED_PALE = "#C8897F"
RED_FAINT = "#EEDBD8"
CREAM = "#F2EDD7"
CREAM_DARK = "#E8E0C0"
WHITE = "#FFFDF5"
TEXT_DARK = "#2C1A0E"
TEXT_MID = "#5C3A1E"
TEXT_LIGHT = "#8B6347"

FONT = "Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif"
FONT_DISPLAY = "'Inter', 'Helvetica Neue', Arial, sans-serif"

# ── CUSTOM CSS ───────────────────────────────────────────────────────────────
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;900&display=swap');

html, body, [class*="css"] {{
    font-family: {FONT} !important;
}}
.main .block-container {{ padding-top: 0; }}

.lucci-header {{
    background: {RED};
    border-bottom: 4px solid {TEXT_DARK};
    padding: 20px 40px;
    margin: -1rem -1rem 1.5rem -1rem;
}}
.lucci-title {{
    font-family: {FONT_DISPLAY};
    font-size: 36px;
    font-weight: 900;
    color: white;
    letter-spacing: 0.06em;
    line-height: 1;
}}
.lucci-subtitle {{
    font-size: 12px;
    color: rgba(255,255,255,0.65);
    letter-spacing: 0.15em;
    text-transform: uppercase;
    margin-left: 14px;
    font-weight: 500;
}}
.lucci-period {{
    font-size: 11px;
    color: rgba(255,255,255,0.5);
    letter-spacing: 0.12em;
    text-transform: uppercase;
    margin-top: 4px;
}}

.kpi-card {{
    border: 2px solid {RED_FAINT};
    padding: 20px 22px;
    background: {WHITE};
    display: flex;
    flex-direction: column;
    gap: 4px;
    height: 100%;
    min-height: 110px;
    border-radius: 6px;
    box-sizing: border-box;
}}
.kpi-card-dark {{
    border: 2px solid {RED};
    padding: 20px 22px;
    background: {RED};
    display: flex;
    flex-direction: column;
    gap: 4px;
    height: 100%;
    min-height: 110px;
    border-radius: 6px;
    box-sizing: border-box;
}}
.kpi-label {{
    font-size: 11px;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: {TEXT_MID};
    font-weight: 600;
}}
.kpi-label-dark {{
    font-size: 11px;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: {RED_FAINT};
    font-weight: 600;
}}
.kpi-value {{
    font-size: 32px;
    font-weight: 900;
    color: {RED};
    font-family: {FONT_DISPLAY};
    line-height: 1.1;
}}
.kpi-value-dark {{
    font-size: 32px;
    font-weight: 900;
    color: white;
    font-family: {FONT_DISPLAY};
    line-height: 1.1;
}}
.kpi-sub {{
    font-size: 13px;
    color: {TEXT_MID};
}}
.kpi-sub-dark {{
    font-size: 13px;
    color: rgba(255,255,255,0.7);
}}
.goal-badge {{
    display: inline-block;
    padding: 2px 8px;
    border-radius: 3px;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.04em;
    margin-top: 6px;
    width: fit-content;
}}
.goal-badge-ahead {{ background: #166534; color: white; }}
.goal-badge-close {{ background: #a16207; color: white; }}
.goal-badge-behind {{ background: #991b1b; color: white; }}
.goal-benchmark {{
    font-size: 11px;
    color: {TEXT_LIGHT};
    letter-spacing: 0.04em;
    margin-top: 2px;
}}
.goal-benchmark-dark {{
    font-size: 11px;
    color: rgba(255,255,255,0.55);
    letter-spacing: 0.04em;
    margin-top: 2px;
}}

.section-title {{
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 10px;
}}
.section-bar {{
    width: 4px;
    height: 22px;
    background: {RED};
    display: inline-block;
    border-radius: 2px;
}}
.section-text {{
    font-size: 13px;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: {RED};
    font-weight: 800;
}}

.highlight-banner {{
    background: {RED};
    border: 3px solid {TEXT_DARK};
    padding: 22px 30px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 24px;
    margin-top: 1rem;
    border-radius: 6px;
}}

.footer-text {{
    text-align: center;
    color: {TEXT_MID};
    font-size: 11px;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    margin-top: 2rem;
}}

/* Table legibility */
table {{ font-size: 13px !important; }}
thead tr th {{
    background: {RED} !important;
    color: white !important;
    font-weight: 700 !important;
    font-size: 11px !important;
    letter-spacing: 0.08em !important;
    text-transform: uppercase !important;
}}

/* Streamlit overrides for legibility */
.stDataFrame {{ font-size: 13px; }}
div[data-testid="stMetricValue"] {{ font-size: 28px !important; }}

/* Custom styled table */
.styled-table {{
    width: 100%;
    border-collapse: collapse;
    font-family: {FONT};
    font-size: 13px;
    margin-bottom: 1rem;
}}
.styled-table thead th {{
    background: {TEXT_DARK} !important;
    color: white !important;
    font-weight: 700;
    font-size: 11px;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    padding: 10px 12px;
    text-align: left;
    border: 1px solid {TEXT_DARK};
}}
.styled-table tbody td {{
    padding: 8px 12px;
    border: 1px solid {CREAM_DARK};
    color: {TEXT_DARK};
}}
.styled-table tbody tr:nth-child(odd) {{
    background: {CREAM};
}}
.styled-table tbody tr:nth-child(even) {{
    background: {WHITE};
}}
.styled-table .positive {{
    color: #1a7a1a;
    font-weight: 600;
}}
.styled-table .negative {{
    color: {RED};
    font-weight: 600;
}}
</style>
""", unsafe_allow_html=True)

# ── HEADER ───────────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="lucci-header">
    <div style="display:flex; align-items:baseline; justify-content:space-between;">
        <div style="display:flex; align-items:baseline;">
            <span class="lucci-title">LUCCI</span>
            <span class="lucci-subtitle">Lambrusco Reggiano DOC</span>
        </div>
        <div style="text-align:right;">
            <p style="margin:0; font-size:10px; color:rgba(255,255,255,0.55); letter-spacing:0.12em; text-transform:uppercase;">Data as of</p>
            <p style="margin:0; font-size:13px; color:rgba(255,255,255,0.95); font-weight:700;">Depletions: 12/11/26</p>
        </div>
    </div>
    <p class="lucci-period">Sales Intelligence Dashboard &middot; Samples / internal accounts excluded from depletions</p>
</div>
""", unsafe_allow_html=True)


# ── HELPERS ──────────────────────────────────────────────────────────────────
def kpi(label, value, sub="", dark=False):
    s = "-dark" if dark else ""
    sub_text = sub if sub else "&nbsp;"
    return f"""
    <div class="kpi-card{s}">
        <span class="kpi-label{s}">{label}</span>
        <span class="kpi-value{s}">{value}</span>
        <span class="kpi-sub{s}">{sub_text}</span>
    </div>"""


def _goal_class(delta_pts, higher_is_better, close_threshold):
    """Pick ahead/close/behind bucket for a numeric delta."""
    if higher_is_better:
        if delta_pts >= 0:
            return "goal-badge-ahead", "ON TRACK"
        if abs(delta_pts) <= close_threshold:
            return "goal-badge-close", "CLOSE"
        return "goal-badge-behind", "BEHIND"
    # lower-is-better (e.g. stale %)
    if delta_pts <= 0:
        return "goal-badge-ahead", "ON TRACK"
    if delta_pts <= close_threshold:
        return "goal-badge-close", "CLOSE"
    return "goal-badge-behind", "BEHIND"


def kpi_goal(label, actual_num, target_num, unit="%", sub_prefix="", dark=False,
             higher_is_better=True, close_threshold=5, fmt="{:.1f}", target_label="Goal"):
    """KPI card with inline goal-vs-benchmark badge. actual/target as raw numbers."""
    s = "-dark" if dark else ""
    delta = actual_num - target_num
    badge_class, badge_text = _goal_class(delta, higher_is_better, close_threshold)
    sign = "+" if delta >= 0 else ""
    delta_str = f"{sign}{delta:.1f}{unit}" if unit == "%" else f"{sign}{delta:.1f}"
    value_str = fmt.format(actual_num) + unit
    target_str = fmt.format(target_num) + unit
    sub_block = f'<span class="kpi-sub{s}">{sub_prefix}</span>' if sub_prefix else ''
    return f"""
    <div class="kpi-card{s}">
        <span class="kpi-label{s}">{label}</span>
        <span class="kpi-value{s}">{value_str}</span>
        <span class="goal-benchmark{s}">{target_label}: {target_str} · Δ {delta_str}</span>
        <span class="goal-badge {badge_class}">{badge_text}</span>
        {sub_block}
    </div>"""


def section_title(text):
    st.markdown(f"""
    <div class="section-title">
        <span class="section-bar"></span>
        <span class="section-text">{text}</span>
    </div>""", unsafe_allow_html=True)


CHART_FONT = dict(family=FONT, color=TEXT_DARK, size=12)
CHART_LAYOUT = dict(
    plot_bgcolor=WHITE,
    paper_bgcolor=WHITE,
    font=CHART_FONT,
    margin=dict(l=10, r=10, t=10, b=10),
    xaxis=dict(showgrid=False, showline=False),
    yaxis=dict(showgrid=True, gridcolor=CREAM_DARK, showline=False),
    showlegend=False,
    height=280,
)


def bar_chart(df, x, y, color=RED, horizontal=False):
    if horizontal:
        fig = px.bar(df, y=x, x=y, orientation="h", color_discrete_sequence=[color])
    else:
        fig = px.bar(df, x=x, y=y, color_discrete_sequence=[color])
    fig.update_layout(**CHART_LAYOUT)
    if horizontal:
        fig.update_layout(
            xaxis=dict(showgrid=True, gridcolor=CREAM_DARK, showline=False),
            yaxis=dict(showgrid=False, showline=False, autorange="reversed"),
        )
    return fig


def grouped_bar(df, x, y1, y2, name1, name2, color1=RED, color2=RED_PALE, horizontal=False):
    fig = go.Figure()
    if horizontal:
        fig.add_trace(go.Bar(y=df[x], x=df[y1], name=name1, marker_color=color1, orientation="h"))
        fig.add_trace(go.Bar(y=df[x], x=df[y2], name=name2, marker_color=color2, orientation="h"))
    else:
        fig.add_trace(go.Bar(x=df[x], y=df[y1], name=name1, marker_color=color1))
        fig.add_trace(go.Bar(x=df[x], y=df[y2], name=name2, marker_color=color2))
    layout = {**CHART_LAYOUT, "barmode": "group", "showlegend": True}
    layout["legend"] = dict(orientation="h", yanchor="bottom", y=1.02, font=dict(size=11))
    fig.update_layout(**layout)
    if horizontal:
        fig.update_layout(
            xaxis=dict(showgrid=True, gridcolor=CREAM_DARK, showline=False),
            yaxis=dict(showgrid=False, showline=False, autorange="reversed"),
            height=360,
        )
    return fig


def dual_axis_line(df, x, y1, y2, name1, name2, color1=RED, color2="#8B6347"):
    """Dual-axis line chart: y1 on left axis, y2 on right axis."""
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df[x], y=df[y1], name=name1, mode="lines+markers",
                             line=dict(color=color1, width=2.5), marker=dict(size=7)))
    fig.add_trace(go.Scatter(x=df[x], y=df[y2], name=name2, mode="lines+markers",
                             line=dict(color=color2, width=2.5, dash="dot"),
                             marker=dict(size=7), yaxis="y2"))
    layout = {**CHART_LAYOUT, "showlegend": True}
    layout["legend"] = dict(orientation="h", yanchor="bottom", y=1.02, font=dict(size=11))
    layout["yaxis"]  = dict(title=name1, showgrid=True, gridcolor=CREAM_DARK,
                            showline=False, tickfont=dict(size=11))
    layout["yaxis2"] = dict(title=name2, overlaying="y", side="right",
                             showgrid=False, showline=False, tickfont=dict(size=11))
    layout["height"] = 340
    fig.update_layout(**layout)
    fig.update_xaxes(showgrid=False, showline=False, tickfont=dict(size=11))
    return fig


def styled_table(df, columns=None, fmt=None):
    """Render a DataFrame as a styled HTML table with alternating row colors.
    fmt: dict of column -> format function for cell values.
    """
    if columns is None:
        columns = df.columns.tolist()
    html = '<table class="styled-table"><thead><tr>'
    for col in columns:
        html += f"<th>{col}</th>"
    html += "</tr></thead><tbody>"
    for _, row in df.iterrows():
        html += "<tr>"
        for col in columns:
            val = row[col]
            cell = ""
            if fmt and col in fmt:
                cell = fmt[col](val)
            elif isinstance(val, float):
                cell = f"{val:,.2f}"
            else:
                cell = str(val)
            # Color coding for change columns
            css_class = ""
            if "change" in col.lower() or "% " in col.lower() or "growth" in col.lower():
                try:
                    num = float(str(val).replace(",", "").replace("%", "").replace("+", ""))
                    if num > 0:
                        css_class = ' class="positive"'
                    elif num < 0:
                        css_class = ' class="negative"'
                except (ValueError, TypeError):
                    pass
            html += f"<td{css_class}>{cell}</td>"
        html += "</tr>"
    html += "</tbody></table>"
    return html


def change_fmt(val):
    """Format a numeric change value with +/- sign."""
    if pd.isna(val) or val == "—":
        return "—"
    v = float(val)
    if v > 0:
        return f"+{v:,.2f}"
    elif v < 0:
        return f"{v:,.2f}"
    return "0.00"


def pct_change_fmt(val):
    """Format a percentage change value."""
    if pd.isna(val) or val == "—" or val == float("inf") or val == float("-inf"):
        return "—"
    v = float(val)
    if v > 0:
        return f"+{v:.1f}%"
    elif v < 0:
        return f"{v:.1f}%"
    return "0.0%"


# ══════════════════════════════════════════════════════════════════════════════
# DATA
# ══════════════════════════════════════════════════════════════════════════════

# Source: Ethica Depletions 06.26.26 tab (data through Jun 26, 2026)
# June is now complete. July is partial (10 days).
# TIGHTENED EXCLUSIONS — A POD must represent REAL distribution. Excluded:
#   1) Samples: SAMPLE, F&F Fine Wine, SGWS-HOUSE/SGWS-TEAM, TEAM #, REP # / SALES REP,
#      ETHICA WINES, UNCLASSIFIED ACCOUNT, BERKELEY BOWL - WAREHOUSE, CORPORATE WITHDRAWAL.
#   2) Person-name accounts (Mixed Case + ALL-CAPS "LASTNAME  FIRSTNAME") — DTC samples.
#   3) NON-RETAIL trade channel (Ethica's rep/DTC allocation channel).
#   4) Zero-bottle YTD accounts (cancelled/reversed orders).
# Total excluded: 201 rows / 101.17 cases / 201 PODs.
# PODs are unique distribution points (no double-counting repeat purchases).
# "New PODs" = accounts activated for the FIRST time in a given month.
DEPLETION_AS_OF = "12/11/2026"

# ─── REORDER METRICS + COHORT ANALYSIS ────────────────────────────────────
# Rewritten by apply_dashboard_update.py from refresh_dashboard.py each week.
# "Had time to reorder" excludes PODs whose first order fell in the current
# partial month (they haven't had a chance to come back yet).
REORDER_METRICS = {
    "reorder_rate_pct":      42.7,
    "reorder_rate_on_pct":   28.9,
    "reorder_rate_off_pct":  49.6,
    "reorder_count":         947,
    "eligible_pods":         2220,
    "reorder_cases":         3381.92,
    "first_order_cases":     2793.92,
    "reorder_volume_pct":    54.8,
    "partial_month_split":   {
        "month": "Dec MTD",
        "cases_from_existing_pods": 287.33,
        "cases_from_new_pods":      33.17,
        "pct_from_existing":        89.7,
        "pct_from_new":             10.3,
    },
    "cohort_velocity": [
        {"first_month": "Dec", "pods": 26, "avg_ytd_cases": 8.02, "months_tracked": 11, "avg_monthly_velocity": 0.73},
        {"first_month": "Jan", "pods": 199, "avg_ytd_cases": 5.52, "months_tracked": 10, "avg_monthly_velocity": 0.55},
        {"first_month": "Feb", "pods": 349, "avg_ytd_cases": 3.91, "months_tracked": 9, "avg_monthly_velocity": 0.43},
        {"first_month": "Mar", "pods": 466, "avg_ytd_cases": 2.24, "months_tracked": 8, "avg_monthly_velocity": 0.28},
        {"first_month": "Apr", "pods": 214, "avg_ytd_cases": 2.82, "months_tracked": 7, "avg_monthly_velocity": 0.4},
        {"first_month": "May", "pods": 285, "avg_ytd_cases": 2.66, "months_tracked": 6, "avg_monthly_velocity": 0.44},
        {"first_month": "Jun", "pods": 240, "avg_ytd_cases": 1.57, "months_tracked": 5, "avg_monthly_velocity": 0.31},
        {"first_month": "Jul", "pods": 167, "avg_ytd_cases": 1.35, "months_tracked": 4, "avg_monthly_velocity": 0.34},
        {"first_month": "Aug", "pods": 128, "avg_ytd_cases": 1.05, "months_tracked": 3, "avg_monthly_velocity": 0.35},
        {"first_month": "Sep", "pods": 145, "avg_ytd_cases": 1.46, "months_tracked": 2, "avg_monthly_velocity": 0.73},
        {"first_month": "Oct", "pods": 131, "avg_ytd_cases": 1.11, "months_tracked": 1, "avg_monthly_velocity": 1.11},
        {"first_month": "Nov", "pods": 112, "avg_ytd_cases": 0.88, "months_tracked": 1, "avg_monthly_velocity": 0.88},
        {"first_month": "Dec MTD", "pods": 50, "avg_ytd_cases": 0.66, "months_tracked": 1, "avg_monthly_velocity": 0.66},
    ],
}

# ─── 2026 BENCHMARKS (from "Path to 25,000 Cases" plan) ───────────────────────
# Top-level goals to compare live performance against. Reorder + New PODs/wk are
# 2026-year targets; cases/POD/year are 2027 plan targets but useful directional
# benchmarks mid-year. Channel mix is the 2027 plan mix we're moving toward.
BENCHMARKS_2026 = {
    "new_pods_per_week":        48,     # 2,500 PODs / 52 weeks
    "reorder_rate_overall_pct": 45.0,   # 2026 overall "used in the plan"
    "reorder_rate_on_pct":      30.0,   # 2026 on-prem
    "reorder_rate_off_pct":     52.0,   # 2026 off-prem
    "cases_per_pod_year_new":   7.0,    # 2027 plan: new PODs avg 7 cs/yr
    "cases_per_pod_year_existing": 6.0, # 2027 plan: reordering existing PODs avg 6 cs/yr
    "channel_on_target_pct":    36.0,   # 2027 plan mix (ON)
    "channel_off_target_pct":   64.0,   # 2027 plan mix (OFF)
}

grand_monthly = pd.DataFrame([
    {"Month": "Nov", "Cases": 1.00, "PODs": 1},
    {"Month": "Dec", "Cases": 26.50, "PODs": 27},
    {"Month": "Jan", "Cases": 254.92, "PODs": 201},
    {"Month": "Feb", "Cases": 611.83, "PODs": 394},
    {"Month": "Mar", "Cases": 576.50, "PODs": 573},
    {"Month": "Apr", "Cases": 486.08, "PODs": 377},
    {"Month": "May", "Cases": 666.92, "PODs": 554},
    {"Month": "Jun", "Cases": 710.67, "PODs": 557},
    {"Month": "Jul", "Cases": 739.42, "PODs": 541},
    {"Month": "Aug", "Cases": 524.00, "PODs": 466},
    {"Month": "Sep", "Cases": 715.33, "PODs": 480},
    {"Month": "Oct", "Cases": 766.25, "PODs": 540},
    {"Month": "Nov26", "Cases": 762.08, "PODs": 553},
    {"Month": "Dec26", "Cases": 331.42, "PODs": 274},
])

combined_monthly = pd.DataFrame([
    {"Month": "Nov", "On-Premise": 0.00, "Off-Premise": 1.00},
    {"Month": "Dec", "On-Premise": 16.33, "Off-Premise": 10.17},
    {"Month": "Jan", "On-Premise": 29.33, "Off-Premise": 225.58},
    {"Month": "Feb", "On-Premise": 122.33, "Off-Premise": 489.50},
    {"Month": "Mar", "On-Premise": 164.00, "Off-Premise": 412.50},
    {"Month": "Apr", "On-Premise": 207.83, "Off-Premise": 278.25},
    {"Month": "May", "On-Premise": 256.17, "Off-Premise": 410.75},
    {"Month": "Jun", "On-Premise": 247.50, "Off-Premise": 463.17},
    {"Month": "Jul", "On-Premise": 231.42, "Off-Premise": 508.00},
    {"Month": "Aug", "On-Premise": 169.00, "Off-Premise": 355.00},
    {"Month": "Sep", "On-Premise": 230.67, "Off-Premise": 484.67},
    {"Month": "Oct", "On-Premise": 294.83, "Off-Premise": 471.42},
    {"Month": "Nov26", "On-Premise": 244.75, "Off-Premise": 517.33},
    {"Month": "Dec26", "On-Premise": 83.25, "Off-Premise": 248.17},
])

# Channel breakdown — chronological (oldest → newest)
channel_detail = pd.DataFrame([
    {"Month": "Nov 2025", "Short": "Nov", "Total Depletions": 1.00, "Total PODs": 1, "On-Premise": 0.00, "Off-Premise": 1.00},
    {"Month": "Dec 2025", "Short": "Dec", "Total Depletions": 26.50, "Total PODs": 27, "On-Premise": 16.33, "Off-Premise": 10.17},
    {"Month": "Jan 2026", "Short": "Jan", "Total Depletions": 254.92, "Total PODs": 201, "On-Premise": 29.33, "Off-Premise": 225.58},
    {"Month": "Feb 2026", "Short": "Feb", "Total Depletions": 611.83, "Total PODs": 394, "On-Premise": 122.33, "Off-Premise": 489.50},
    {"Month": "Mar 2026", "Short": "Mar", "Total Depletions": 576.50, "Total PODs": 573, "On-Premise": 164.00, "Off-Premise": 412.50},
    {"Month": "Apr 2026", "Short": "Apr", "Total Depletions": 486.08, "Total PODs": 377, "On-Premise": 207.83, "Off-Premise": 278.25},
    {"Month": "May 2026", "Short": "May", "Total Depletions": 666.92, "Total PODs": 554, "On-Premise": 256.17, "Off-Premise": 410.75},
    {"Month": "Jun 2026", "Short": "Jun", "Total Depletions": 710.67, "Total PODs": 557, "On-Premise": 247.50, "Off-Premise": 463.17},
    {"Month": "Jul 2026", "Short": "Jul", "Total Depletions": 739.42, "Total PODs": 541, "On-Premise": 231.42, "Off-Premise": 508.00},
    {"Month": "Aug 2026", "Short": "Aug", "Total Depletions": 524.00, "Total PODs": 466, "On-Premise": 169.00, "Off-Premise": 355.00},
    {"Month": "Sep 2026", "Short": "Sep", "Total Depletions": 715.33, "Total PODs": 480, "On-Premise": 230.67, "Off-Premise": 484.67},
    {"Month": "Oct 2026", "Short": "Oct", "Total Depletions": 766.25, "Total PODs": 540, "On-Premise": 294.83, "Off-Premise": 471.42},
    {"Month": "Nov 2026", "Short": "Nov26", "Total Depletions": 762.08, "Total PODs": 553, "On-Premise": 244.75, "Off-Premise": 517.33},
    {"Month": "Dec 2026 (MTD 12/11)", "Short": "Dec26", "Total Depletions": 331.42, "Total PODs": 274, "On-Premise": 83.25, "Off-Premise": 248.17},
])

# Same-period MTD comparison for partial months.
# Oct 2026 final; depletion data as of 11/13/2026.
PRIOR_MTD = {}

# Compute change vs last month. For partial months, use same-period MTD instead of full prior month.
depl_vals = channel_detail["Total Depletions"].tolist()
pod_vals = channel_detail["Total PODs"].tolist()
short_vals = channel_detail["Short"].tolist()
changes, pct_changes, pod_changes, pod_pct_changes, prior_refs = [], [], [], [], []
for i in range(len(depl_vals)):
    if i > 0:
        short = short_vals[i]
        if short in PRIOR_MTD:
            prev_cases = PRIOR_MTD[short]["cases"]
            prev_pods = PRIOR_MTD[short]["pods"]
            ref_label = PRIOR_MTD[short]["ref"]
        else:
            prev_cases = depl_vals[i - 1]
            prev_pods = pod_vals[i - 1]
            ref_label = "vs full LM"
        chg = depl_vals[i] - prev_cases
        pct = (chg / prev_cases * 100) if prev_cases > 0 else float("inf")
        pchg = pod_vals[i] - prev_pods
        ppct = (pchg / prev_pods * 100) if prev_pods > 0 else float("inf")
        changes.append(chg)
        pct_changes.append(pct)
        pod_changes.append(pchg)
        pod_pct_changes.append(ppct)
        prior_refs.append(ref_label)
    else:
        changes.append(None)
        pct_changes.append(None)
        pod_changes.append(None)
        pod_pct_changes.append(None)
        prior_refs.append("")
channel_detail["Depl Change vs LM"] = changes
channel_detail["% Change vs LM"] = pct_changes
channel_detail["PODs Change vs LM"] = pod_changes
channel_detail["PODs % Change"] = pod_pct_changes
channel_detail["Compare Ref"] = prior_refs

# ON-PREMISE state data (from latest depletion tab, tight scrub applied)
on_states = pd.DataFrame([
    {"State": "CA", "YTD Cases": 606.25, "YTD PODs": 193, "Apr Cases": 55.58, "Apr PODs": 36, "May Cases": 86.92, "May PODs": 50, "Jun Cases": 55.83, "Jun PODs": 30, "Jul Cases": 53.58, "Jul PODs": 33, "Aug Cases": 46.08, "Aug PODs": 32, "Sep Cases": 53.92, "Sep PODs": 28, "Oct Cases": 83.33, "Oct PODs": 45, "New Aug PODs": 13, "New Sep PODs": 9, "New Oct PODs": 19, "Nov Cases": 59.17, "Nov PODs": 34, "New Nov PODs": 5, "Dec Cases": 6.08, "Dec PODs": 5, "New Dec PODs": 1},
    {"State": "NY", "YTD Cases": 333.58, "YTD PODs": 67, "Apr Cases": 19.17, "Apr PODs": 11, "May Cases": 33.75, "May PODs": 15, "Jun Cases": 52.08, "Jun PODs": 12, "Jul Cases": 29.00, "Jul PODs": 13, "Aug Cases": 19.08, "Aug PODs": 13, "Sep Cases": 45.17, "Sep PODs": 13, "Oct Cases": 41.67, "Oct PODs": 18, "New Aug PODs": 7, "New Sep PODs": 4, "New Oct PODs": 9, "Nov Cases": 33.42, "Nov PODs": 17, "New Nov PODs": 4, "Dec Cases": 22.00, "Dec PODs": 10, "New Dec PODs": 2},
    {"State": "IL", "YTD Cases": 235.17, "YTD PODs": 149, "Apr Cases": 24.42, "Apr PODs": 9, "May Cases": 19.08, "May PODs": 17, "Jun Cases": 29.08, "Jun PODs": 23, "Jul Cases": 39.00, "Jul PODs": 17, "Aug Cases": 10.42, "Aug PODs": 14, "Sep Cases": 14.92, "Sep PODs": 14, "Oct Cases": 22.50, "Oct PODs": 16, "New Aug PODs": 9, "New Sep PODs": 8, "New Oct PODs": 9, "Nov Cases": 17.83, "Nov PODs": 15, "New Nov PODs": 8, "Dec Cases": 8.00, "Dec PODs": 3, "New Dec PODs": 0},
    {"State": "FL", "YTD Cases": 192.00, "YTD PODs": 99, "Apr Cases": 35.08, "Apr PODs": 11, "May Cases": 10.67, "May PODs": 13, "Jun Cases": 9.50, "Jun PODs": 10, "Jul Cases": 23.17, "Jul PODs": 15, "Aug Cases": 12.08, "Aug PODs": 8, "Sep Cases": 10.58, "Sep PODs": 12, "Oct Cases": 21.33, "Oct PODs": 23, "New Aug PODs": 1, "New Sep PODs": 7, "New Oct PODs": 17, "Nov Cases": 32.08, "Nov PODs": 19, "New Nov PODs": 10, "Dec Cases": 14.25, "Dec PODs": 13, "New Dec PODs": 5},
    {"State": "NJ", "YTD Cases": 171.00, "YTD PODs": 36, "Apr Cases": 6.25, "Apr PODs": 6, "May Cases": 21.67, "May PODs": 13, "Jun Cases": 15.00, "Jun PODs": 7, "Jul Cases": 25.42, "Jul PODs": 15, "Aug Cases": 13.17, "Aug PODs": 7, "Sep Cases": 12.17, "Sep PODs": 8, "Oct Cases": 25.25, "Oct PODs": 13, "New Aug PODs": 1, "New Sep PODs": 1, "New Oct PODs": 3, "Nov Cases": 15.08, "Nov PODs": 8, "New Nov PODs": 2, "Dec Cases": 7.00, "Dec PODs": 5, "New Dec PODs": 0},
    {"State": "TX", "YTD Cases": 143.17, "YTD PODs": 47, "Apr Cases": 17.75, "Apr PODs": 12, "May Cases": 15.17, "May PODs": 13, "Jun Cases": 14.50, "Jun PODs": 12, "Jul Cases": 9.42, "Jul PODs": 8, "Aug Cases": 8.00, "Aug PODs": 9, "Sep Cases": 14.17, "Sep PODs": 9, "Oct Cases": 23.00, "Oct PODs": 12, "New Aug PODs": 3, "New Sep PODs": 3, "New Oct PODs": 5, "Nov Cases": 14.67, "Nov PODs": 13, "New Nov PODs": 3, "Dec Cases": 4.17, "Dec PODs": 6, "New Dec PODs": 2},
    {"State": "NV", "YTD Cases": 96.00, "YTD PODs": 12, "Apr Cases": 0.00, "Apr PODs": 0, "May Cases": 25.00, "May PODs": 3, "Jun Cases": 17.00, "Jun PODs": 2, "Jul Cases": 4.00, "Jul PODs": 3, "Aug Cases": 12.00, "Aug PODs": 2, "Sep Cases": 19.00, "Sep PODs": 4, "Oct Cases": 8.00, "Oct PODs": 4, "New Aug PODs": 0, "New Sep PODs": 1, "New Oct PODs": 2, "Nov Cases": 3.00, "Nov PODs": 3, "New Nov PODs": 0, "Dec Cases": 2.00, "Dec PODs": 2, "New Dec PODs": 1},
    {"State": "AZ", "YTD Cases": 82.58, "YTD PODs": 64, "Apr Cases": 10.25, "Apr PODs": 7, "May Cases": 0.58, "May PODs": 5, "Jun Cases": 8.58, "Jun PODs": 9, "Jul Cases": 4.17, "Jul PODs": 4, "Aug Cases": 4.08, "Aug PODs": 4, "Sep Cases": 4.08, "Sep PODs": 4, "Oct Cases": 10.17, "Oct PODs": 7, "New Aug PODs": 1, "New Sep PODs": 2, "New Oct PODs": 4, "Nov Cases": 6.17, "Nov PODs": 8, "New Nov PODs": 2, "Dec Cases": 4.67, "Dec PODs": 7, "New Dec PODs": 3},
    {"State": "CO", "YTD Cases": 71.75, "YTD PODs": 22, "Apr Cases": 5.00, "Apr PODs": 3, "May Cases": 11.33, "May PODs": 7, "Jun Cases": 9.00, "Jun PODs": 7, "Jul Cases": 9.50, "Jul PODs": 7, "Aug Cases": 5.50, "Aug PODs": 6, "Sep Cases": 6.33, "Sep PODs": 6, "Oct Cases": 7.00, "Oct PODs": 5, "New Aug PODs": 2, "New Sep PODs": 2, "New Oct PODs": 3, "Nov Cases": 10.00, "Nov PODs": 5, "New Nov PODs": 0, "Dec Cases": 2.58, "Dec PODs": 3, "New Dec PODs": 1},
    {"State": "VA", "YTD Cases": 51.67, "YTD PODs": 16, "Apr Cases": 3.00, "Apr PODs": 2, "May Cases": 8.50, "May PODs": 4, "Jun Cases": 0.00, "Jun PODs": 0, "Jul Cases": 0.00, "Jul PODs": 0, "Aug Cases": 7.00, "Aug PODs": 3, "Sep Cases": 6.00, "Sep PODs": 1, "Oct Cases": 17.00, "Oct PODs": 2, "New Aug PODs": 2, "New Sep PODs": 1, "New Oct PODs": 1, "Nov Cases": 5.00, "Nov PODs": 1, "New Nov PODs": 0, "Dec Cases": 0.00, "Dec PODs": 0, "New Dec PODs": 0},
    {"State": "MA", "YTD Cases": 46.58, "YTD PODs": 29, "Apr Cases": 5.08, "Apr PODs": 3, "May Cases": 2.33, "May PODs": 5, "Jun Cases": 12.58, "Jun PODs": 12, "Jul Cases": 1.17, "Jul PODs": 3, "Aug Cases": 7.50, "Aug PODs": 9, "Sep Cases": 6.08, "Sep PODs": 4, "Oct Cases": 4.25, "Oct PODs": 4, "New Aug PODs": 4, "New Sep PODs": 1, "New Oct PODs": 2, "Nov Cases": 6.25, "Nov PODs": 4, "New Nov PODs": 1, "Dec Cases": 1.33, "Dec PODs": 2, "New Dec PODs": 1},
    {"State": "NC", "YTD Cases": 38.75, "YTD PODs": 25, "Apr Cases": 6.33, "Apr PODs": 6, "May Cases": 2.83, "May PODs": 7, "Jun Cases": 1.08, "Jun PODs": 4, "Jul Cases": 4.67, "Jul PODs": 7, "Aug Cases": 4.08, "Aug PODs": 5, "Sep Cases": 5.58, "Sep PODs": 5, "Oct Cases": 5.17, "Oct PODs": 6, "New Aug PODs": 2, "New Sep PODs": 0, "New Oct PODs": 2, "Nov Cases": 7.50, "Nov PODs": 7, "New Nov PODs": 3, "Dec Cases": 1.42, "Dec PODs": 2, "New Dec PODs": 1},
    {"State": "WA", "YTD Cases": 29.50, "YTD PODs": 19, "Apr Cases": 0.33, "Apr PODs": 4, "May Cases": 4.00, "May PODs": 3, "Jun Cases": 3.00, "Jun PODs": 2, "Jul Cases": 1.08, "Jul PODs": 2, "Aug Cases": 3.42, "Aug PODs": 5, "Sep Cases": 12.25, "Sep PODs": 6, "Oct Cases": 1.08, "Oct PODs": 2, "New Aug PODs": 3, "New Sep PODs": 3, "New Oct PODs": 1, "Nov Cases": 4.00, "Nov PODs": 3, "New Nov PODs": 1, "Dec Cases": 0.33, "Dec PODs": 3, "New Dec PODs": 3},
    {"State": "OH", "YTD Cases": 25.42, "YTD PODs": 24, "Apr Cases": 1.67, "Apr PODs": 6, "May Cases": 0.67, "May PODs": 3, "Jun Cases": 2.42, "Jun PODs": 4, "Jul Cases": 3.17, "Jul PODs": 4, "Aug Cases": 1.33, "Aug PODs": 3, "Sep Cases": 2.42, "Sep PODs": 3, "Oct Cases": 3.58, "Oct PODs": 5, "New Aug PODs": 1, "New Sep PODs": 0, "New Oct PODs": 3, "Nov Cases": 3.33, "Nov PODs": 4, "New Nov PODs": 2, "Dec Cases": 0.67, "Dec PODs": 1, "New Dec PODs": 0},
    {"State": "MI", "YTD Cases": 22.50, "YTD PODs": 11, "Apr Cases": 4.58, "Apr PODs": 4, "May Cases": 2.67, "May PODs": 3, "Jun Cases": 5.50, "Jun PODs": 5, "Jul Cases": 2.00, "Jul PODs": 2, "Aug Cases": 1.83, "Aug PODs": 3, "Sep Cases": 1.83, "Sep PODs": 3, "Oct Cases": 0.92, "Oct PODs": 2, "New Aug PODs": 1, "New Sep PODs": 1, "New Oct PODs": 0, "Nov Cases": 2.17, "Nov PODs": 2, "New Nov PODs": 0, "Dec Cases": 0.00, "Dec PODs": 0, "New Dec PODs": 0},
    {"State": "GA", "YTD Cases": 22.08, "YTD PODs": 10, "Apr Cases": 0.50, "Apr PODs": 1, "May Cases": 2.00, "May PODs": 1, "Jun Cases": 1.00, "Jun PODs": 2, "Jul Cases": 3.00, "Jul PODs": 2, "Aug Cases": 3.00, "Aug PODs": 1, "Sep Cases": 2.00, "Sep PODs": 1, "Oct Cases": 4.50, "Oct PODs": 4, "New Aug PODs": 0, "New Sep PODs": 0, "New Oct PODs": 3, "Nov Cases": 5.83, "Nov PODs": 4, "New Nov PODs": 1, "Dec Cases": 0.00, "Dec PODs": 0, "New Dec PODs": 0},
    {"State": "KY", "YTD Cases": 21.42, "YTD PODs": 13, "Apr Cases": 3.00, "Apr PODs": 1, "May Cases": 1.08, "May PODs": 2, "Jun Cases": 3.58, "Jun PODs": 6, "Jul Cases": 3.08, "Jul PODs": 3, "Aug Cases": 1.25, "Aug PODs": 2, "Sep Cases": 1.08, "Sep PODs": 2, "Oct Cases": 2.08, "Oct PODs": 2, "New Aug PODs": 1, "New Sep PODs": 1, "New Oct PODs": 0, "Nov Cases": 4.00, "Nov PODs": 2, "New Nov PODs": 1, "Dec Cases": 1.25, "Dec PODs": 2, "New Dec PODs": 0},
    {"State": "MD", "YTD Cases": 21.08, "YTD PODs": 11, "Apr Cases": 5.17, "Apr PODs": 3, "May Cases": 1.33, "May PODs": 2, "Jun Cases": 3.08, "Jun PODs": 3, "Jul Cases": 0.00, "Jul PODs": 0, "Aug Cases": 1.33, "Aug PODs": 2, "Sep Cases": 2.50, "Sep PODs": 3, "Oct Cases": 3.00, "Oct PODs": 2, "New Aug PODs": 0, "New Sep PODs": 1, "New Oct PODs": 1, "Nov Cases": 1.00, "Nov PODs": 1, "New Nov PODs": 0, "Dec Cases": 0.00, "Dec PODs": 0, "New Dec PODs": 0},
    {"State": "DE", "YTD Cases": 15.08, "YTD PODs": 5, "Apr Cases": 1.00, "Apr PODs": 1, "May Cases": 1.00, "May PODs": 1, "Jun Cases": 1.00, "Jun PODs": 1, "Jul Cases": 5.00, "Jul PODs": 3, "Aug Cases": 1.00, "Aug PODs": 1, "Sep Cases": 1.00, "Sep PODs": 1, "Oct Cases": 2.00, "Oct PODs": 2, "New Aug PODs": 0, "New Sep PODs": 0, "New Oct PODs": 1, "Nov Cases": 1.00, "Nov PODs": 1, "New Nov PODs": 0, "Dec Cases": 1.00, "Dec PODs": 1, "New Dec PODs": 0},
    {"State": "MO", "YTD Cases": 10.33, "YTD PODs": 8, "Apr Cases": 0.00, "Apr PODs": 0, "May Cases": 0.00, "May PODs": 0, "Jun Cases": 0.00, "Jun PODs": 0, "Jul Cases": 3.33, "Jul PODs": 3, "Aug Cases": 1.00, "Aug PODs": 1, "Sep Cases": 2.00, "Sep PODs": 2, "Oct Cases": 2.00, "Oct PODs": 1, "New Aug PODs": 1, "New Sep PODs": 2, "New Oct PODs": 1, "Nov Cases": 1.00, "Nov PODs": 1, "New Nov PODs": 0, "Dec Cases": 1.00, "Dec PODs": 1, "New Dec PODs": 1},
    {"State": "CT", "YTD Cases": 10.00, "YTD PODs": 7, "Apr Cases": 2.00, "Apr PODs": 2, "May Cases": 0.00, "May PODs": 0, "Jun Cases": 0.00, "Jun PODs": 0, "Jul Cases": 2.00, "Jul PODs": 2, "Aug Cases": 1.00, "Aug PODs": 1, "Sep Cases": 2.00, "Sep PODs": 2, "Oct Cases": 0.00, "Oct PODs": 0, "New Aug PODs": 0, "New Sep PODs": 1, "New Oct PODs": 0, "Nov Cases": 0.00, "Nov PODs": 0, "New Nov PODs": 0, "Dec Cases": 2.00, "Dec PODs": 2, "New Dec PODs": 2},
    {"State": "NM", "YTD Cases": 8.92, "YTD PODs": 11, "Apr Cases": 1.17, "Apr PODs": 2, "May Cases": 1.25, "May PODs": 2, "Jun Cases": 1.00, "Jun PODs": 1, "Jul Cases": 1.58, "Jul PODs": 3, "Aug Cases": 2.58, "Aug PODs": 4, "Sep Cases": 0.00, "Sep PODs": 0, "Oct Cases": 1.00, "Oct PODs": 1, "New Aug PODs": 3, "New Sep PODs": 0, "New Oct PODs": 0, "Nov Cases": 0.00, "Nov PODs": 0, "New Nov PODs": 0, "Dec Cases": 0.00, "Dec PODs": 0, "New Dec PODs": 0},
    {"State": "DC", "YTD Cases": 8.92, "YTD PODs": 9, "Apr Cases": 0.00, "Apr PODs": 0, "May Cases": 3.08, "May PODs": 2, "Jun Cases": 0.00, "Jun PODs": 0, "Jul Cases": 0.00, "Jul PODs": 0, "Aug Cases": 1.00, "Aug PODs": 1, "Sep Cases": 2.08, "Sep PODs": 2, "Oct Cases": 0.08, "Oct PODs": 1, "New Aug PODs": 0, "New Sep PODs": 1, "New Oct PODs": 1, "Nov Cases": 1.25, "Nov PODs": 2, "New Nov PODs": 2, "Dec Cases": 0.00, "Dec PODs": 0, "New Dec PODs": 0},
    {"State": "SC", "YTD Cases": 8.08, "YTD PODs": 6, "Apr Cases": 0.50, "Apr PODs": 1, "May Cases": 0.00, "May PODs": 0, "Jun Cases": 1.00, "Jun PODs": 1, "Jul Cases": 1.50, "Jul PODs": 2, "Aug Cases": 1.08, "Aug PODs": 2, "Sep Cases": 1.00, "Sep PODs": 1, "Oct Cases": 1.00, "Oct PODs": 1, "New Aug PODs": 1, "New Sep PODs": 0, "New Oct PODs": 1, "Nov Cases": 1.00, "Nov PODs": 1, "New Nov PODs": 0, "Dec Cases": 1.00, "Dec PODs": 1, "New Dec PODs": 0},
    {"State": "IN", "YTD Cases": 7.58, "YTD PODs": 12, "Apr Cases": 0.00, "Apr PODs": 0, "May Cases": 1.25, "May PODs": 3, "Jun Cases": 1.42, "Jun PODs": 4, "Jul Cases": 2.17, "Jul PODs": 3, "Aug Cases": 0.00, "Aug PODs": 0, "Sep Cases": 2.33, "Sep PODs": 3, "Oct Cases": 0.08, "Oct PODs": 1, "New Aug PODs": 0, "New Sep PODs": 2, "New Oct PODs": 1, "Nov Cases": 0.33, "Nov PODs": 2, "New Nov PODs": 2, "Dec Cases": 0.00, "Dec PODs": 0, "New Dec PODs": 0},
    {"State": "LA", "YTD Cases": 6.25, "YTD PODs": 12, "Apr Cases": 0.00, "Apr PODs": 0, "May Cases": 0.00, "May PODs": 0, "Jun Cases": 0.00, "Jun PODs": 0, "Jul Cases": 0.00, "Jul PODs": 0, "Aug Cases": 0.00, "Aug PODs": 0, "Sep Cases": 0.00, "Sep PODs": 0, "Oct Cases": 0.42, "Oct PODs": 4, "New Aug PODs": 0, "New Sep PODs": 0, "New Oct PODs": 4, "Nov Cases": 5.67, "Nov PODs": 6, "New Nov PODs": 6, "Dec Cases": 0.17, "Dec PODs": 2, "New Dec PODs": 2},
    {"State": "MN", "YTD Cases": 5.83, "YTD PODs": 4, "Apr Cases": 0.00, "Apr PODs": 0, "May Cases": 0.00, "May PODs": 0, "Jun Cases": 0.00, "Jun PODs": 0, "Jul Cases": 0.00, "Jul PODs": 0, "Aug Cases": 0.00, "Aug PODs": 0, "Sep Cases": 0.00, "Sep PODs": 0, "Oct Cases": 3.00, "Oct PODs": 2, "New Aug PODs": 0, "New Sep PODs": 0, "New Oct PODs": 2, "Nov Cases": 1.50, "Nov PODs": 4, "New Nov PODs": 2, "Dec Cases": 1.33, "Dec PODs": 2, "New Dec PODs": 0},
    {"State": "NE", "YTD Cases": 2.25, "YTD PODs": 3, "Apr Cases": 0.00, "Apr PODs": 0, "May Cases": 0.00, "May PODs": 0, "Jun Cases": 0.00, "Jun PODs": 0, "Jul Cases": 0.25, "Jul PODs": 1, "Aug Cases": 0.00, "Aug PODs": 0, "Sep Cases": 0.00, "Sep PODs": 0, "Oct Cases": 0.00, "Oct PODs": 0, "New Aug PODs": 0, "New Sep PODs": 0, "New Oct PODs": 0, "Nov Cases": 2.00, "Nov PODs": 2, "New Nov PODs": 2, "Dec Cases": 0.00, "Dec PODs": 0, "New Dec PODs": 0},
    {"State": "TN", "YTD Cases": 1.33, "YTD PODs": 1, "Apr Cases": 0.00, "Apr PODs": 0, "May Cases": 0.00, "May PODs": 0, "Jun Cases": 0.00, "Jun PODs": 0, "Jul Cases": 0.00, "Jul PODs": 0, "Aug Cases": 0.00, "Aug PODs": 0, "Sep Cases": 0.00, "Sep PODs": 0, "Oct Cases": 1.33, "Oct PODs": 1, "New Aug PODs": 0, "New Sep PODs": 0, "New Oct PODs": 1, "Nov Cases": 0.00, "Nov PODs": 0, "New Nov PODs": 0, "Dec Cases": 0.00, "Dec PODs": 0, "New Dec PODs": 0},
    {"State": "ME", "YTD Cases": 1.25, "YTD PODs": 3, "Apr Cases": 0.00, "Apr PODs": 0, "May Cases": 0.00, "May PODs": 0, "Jun Cases": 0.25, "Jun PODs": 1, "Jul Cases": 0.17, "Jul PODs": 1, "Aug Cases": 0.17, "Aug PODs": 1, "Sep Cases": 0.17, "Sep PODs": 1, "Oct Cases": 0.08, "Oct PODs": 1, "New Aug PODs": 0, "New Sep PODs": 0, "New Oct PODs": 0, "Nov Cases": 0.42, "Nov PODs": 2, "New Nov PODs": 2, "Dec Cases": 0.00, "Dec PODs": 0, "New Dec PODs": 0},
    {"State": "OR", "YTD Cases": 1.08, "YTD PODs": 2, "Apr Cases": 0.00, "Apr PODs": 0, "May Cases": 0.00, "May PODs": 0, "Jun Cases": 0.00, "Jun PODs": 0, "Jul Cases": 0.00, "Jul PODs": 0, "Aug Cases": 0.00, "Aug PODs": 0, "Sep Cases": 0.00, "Sep PODs": 0, "Oct Cases": 0.00, "Oct PODs": 0, "New Aug PODs": 0, "New Sep PODs": 0, "New Oct PODs": 0, "Nov Cases": 0.08, "Nov PODs": 1, "New Nov PODs": 1, "Dec Cases": 1.00, "Dec PODs": 1, "New Dec PODs": 1},
])

# OFF-PREMISE state data (from latest depletion tab, tight scrub applied)
off_states = pd.DataFrame([
    {"State": "CA", "YTD Cases": 1310.92, "YTD PODs": 274, "Apr Cases": 88.92, "Apr PODs": 48, "May Cases": 82.33, "May PODs": 48, "Jun Cases": 108.33, "Jun PODs": 55, "Jul Cases": 116.25, "Jul PODs": 67, "Aug Cases": 84.17, "Aug PODs": 61, "Sep Cases": 110.58, "Sep PODs": 57, "Oct Cases": 162.42, "Oct PODs": 75, "New Aug PODs": 5, "New Sep PODs": 1, "New Oct PODs": 4, "Nov Cases": 175.50, "Nov PODs": 88, "New Nov PODs": 4, "Dec Cases": 17.92, "Dec PODs": 14, "New Dec PODs": 0},
    {"State": "NY", "YTD Cases": 589.83, "YTD PODs": 135, "Apr Cases": 28.17, "Apr PODs": 17, "May Cases": 26.17, "May PODs": 17, "Jun Cases": 50.08, "Jun PODs": 34, "Jul Cases": 62.75, "Jul PODs": 37, "Aug Cases": 47.17, "Aug PODs": 28, "Sep Cases": 89.33, "Sep PODs": 30, "Oct Cases": 52.83, "Oct PODs": 29, "New Aug PODs": 8, "New Sep PODs": 8, "New Oct PODs": 7, "Nov Cases": 50.00, "Nov PODs": 31, "New Nov PODs": 3, "Dec Cases": 55.00, "Dec PODs": 21, "New Dec PODs": 3},
    {"State": "NJ", "YTD Cases": 474.58, "YTD PODs": 97, "Apr Cases": 17.50, "Apr PODs": 10, "May Cases": 23.08, "May PODs": 20, "Jun Cases": 42.58, "Jun PODs": 30, "Jul Cases": 47.33, "Jul PODs": 26, "Aug Cases": 26.75, "Aug PODs": 20, "Sep Cases": 30.25, "Sep PODs": 25, "Oct Cases": 29.58, "Oct PODs": 20, "New Aug PODs": 1, "New Sep PODs": 1, "New Oct PODs": 4, "Nov Cases": 42.08, "Nov PODs": 30, "New Nov PODs": 2, "Dec Cases": 20.08, "Dec PODs": 14, "New Dec PODs": 0},
    {"State": "FL", "YTD Cases": 393.50, "YTD PODs": 102, "Apr Cases": 26.42, "Apr PODs": 19, "May Cases": 80.92, "May PODs": 31, "Jun Cases": 22.08, "Jun PODs": 21, "Jul Cases": 31.83, "Jul PODs": 26, "Aug Cases": 25.08, "Aug PODs": 20, "Sep Cases": 25.75, "Sep PODs": 14, "Oct Cases": 23.75, "Oct PODs": 28, "New Aug PODs": 3, "New Sep PODs": 1, "New Oct PODs": 14, "Nov Cases": 23.83, "Nov PODs": 26, "New Nov PODs": 8, "Dec Cases": 19.33, "Dec PODs": 19, "New Dec PODs": 2},
    {"State": "IL", "YTD Cases": 392.08, "YTD PODs": 115, "Apr Cases": 24.33, "Apr PODs": 24, "May Cases": 31.00, "May PODs": 28, "Jun Cases": 24.67, "Jun PODs": 22, "Jul Cases": 71.25, "Jul PODs": 36, "Aug Cases": 20.00, "Aug PODs": 18, "Sep Cases": 29.50, "Sep PODs": 31, "Oct Cases": 18.25, "Oct PODs": 20, "New Aug PODs": 2, "New Sep PODs": 7, "New Oct PODs": 2, "Nov Cases": 33.00, "Nov PODs": 22, "New Nov PODs": 0, "Dec Cases": 32.00, "Dec PODs": 24, "New Dec PODs": 1},
    {"State": "NC", "YTD Cases": 352.33, "YTD PODs": 280, "Apr Cases": 9.25, "Apr PODs": 34, "May Cases": 44.42, "May PODs": 83, "Jun Cases": 46.17, "Jun PODs": 95, "Jul Cases": 45.25, "Jul PODs": 71, "Aug Cases": 39.75, "Aug PODs": 63, "Sep Cases": 43.25, "Sep PODs": 55, "Oct Cases": 32.00, "Oct PODs": 55, "New Aug PODs": 17, "New Sep PODs": 14, "New Oct PODs": 10, "Nov Cases": 42.08, "Nov PODs": 46, "New Nov PODs": 3, "Dec Cases": 15.00, "Dec PODs": 23, "New Dec PODs": 1},
    {"State": "TX", "YTD Cases": 230.58, "YTD PODs": 45, "Apr Cases": 12.58, "Apr PODs": 14, "May Cases": 17.67, "May PODs": 20, "Jun Cases": 24.50, "Jun PODs": 20, "Jul Cases": 36.25, "Jul PODs": 21, "Aug Cases": 10.17, "Aug PODs": 9, "Sep Cases": 28.17, "Sep PODs": 11, "Oct Cases": 34.00, "Oct PODs": 16, "New Aug PODs": 1, "New Sep PODs": 1, "New Oct PODs": 2, "Nov Cases": 24.58, "Nov PODs": 20, "New Nov PODs": 1, "Dec Cases": 13.42, "Dec PODs": 13, "New Dec PODs": 0},
    {"State": "VA", "YTD Cases": 173.17, "YTD PODs": 177, "Apr Cases": 5.50, "Apr PODs": 9, "May Cases": 15.33, "May PODs": 25, "Jun Cases": 13.25, "Jun PODs": 23, "Jul Cases": 1.50, "Jul PODs": 3, "Aug Cases": 22.50, "Aug PODs": 33, "Sep Cases": 12.00, "Sep PODs": 15, "Oct Cases": 34.25, "Oct PODs": 30, "New Aug PODs": 11, "New Sep PODs": 15, "New Oct PODs": 28, "Nov Cases": 14.25, "Nov PODs": 20, "New Nov PODs": 17, "Dec Cases": 4.50, "Dec PODs": 9, "New Dec PODs": 6},
    {"State": "SC", "YTD Cases": 160.08, "YTD PODs": 91, "Apr Cases": 5.25, "Apr PODs": 6, "May Cases": 26.00, "May PODs": 40, "Jun Cases": 30.42, "Jun PODs": 28, "Jul Cases": 9.42, "Jul PODs": 18, "Aug Cases": 8.67, "Aug PODs": 12, "Sep Cases": 20.67, "Sep PODs": 13, "Oct Cases": 22.83, "Oct PODs": 16, "New Aug PODs": 2, "New Sep PODs": 3, "New Oct PODs": 9, "Nov Cases": 19.50, "Nov PODs": 13, "New Nov PODs": 1, "Dec Cases": 9.00, "Dec PODs": 8, "New Dec PODs": 1},
    {"State": "MA", "YTD Cases": 138.00, "YTD PODs": 35, "Apr Cases": 7.00, "Apr PODs": 6, "May Cases": 19.08, "May PODs": 18, "Jun Cases": 27.08, "Jun PODs": 12, "Jul Cases": 22.08, "Jul PODs": 10, "Aug Cases": 15.17, "Aug PODs": 8, "Sep Cases": 11.92, "Sep PODs": 5, "Oct Cases": 8.00, "Oct PODs": 3, "New Aug PODs": 1, "New Sep PODs": 0, "New Oct PODs": 1, "Nov Cases": 16.33, "Nov PODs": 7, "New Nov PODs": 2, "Dec Cases": 11.33, "Dec PODs": 6, "New Dec PODs": 1},
    {"State": "MI", "YTD Cases": 88.42, "YTD PODs": 39, "Apr Cases": 21.92, "Apr PODs": 25, "May Cases": 3.50, "May PODs": 5, "Jun Cases": 7.00, "Jun PODs": 8, "Jul Cases": 8.92, "Jul PODs": 10, "Aug Cases": 12.92, "Aug PODs": 12, "Sep Cases": 8.17, "Sep PODs": 9, "Oct Cases": 8.25, "Oct PODs": 8, "New Aug PODs": 2, "New Sep PODs": 2, "New Oct PODs": 0, "Nov Cases": 11.67, "Nov PODs": 12, "New Nov PODs": 1, "Dec Cases": 0.00, "Dec PODs": 0, "New Dec PODs": 0},
    {"State": "CT", "YTD Cases": 87.42, "YTD PODs": 41, "Apr Cases": 8.17, "Apr PODs": 8, "May Cases": 6.00, "May PODs": 5, "Jun Cases": 6.75, "Jun PODs": 8, "Jul Cases": 8.42, "Jul PODs": 8, "Aug Cases": 1.00, "Aug PODs": 1, "Sep Cases": 9.00, "Sep PODs": 6, "Oct Cases": 3.00, "Oct PODs": 3, "New Aug PODs": 1, "New Sep PODs": 1, "New Oct PODs": 0, "Nov Cases": 5.25, "Nov PODs": 6, "New Nov PODs": 2, "Dec Cases": 6.00, "Dec PODs": 6, "New Dec PODs": 0},
    {"State": "WA", "YTD Cases": 65.33, "YTD PODs": 26, "Apr Cases": 0.08, "Apr PODs": 1, "May Cases": 6.00, "May PODs": 3, "Jun Cases": 6.17, "Jun PODs": 4, "Jul Cases": 1.00, "Jul PODs": 1, "Aug Cases": 4.25, "Aug PODs": 5, "Sep Cases": 28.42, "Sep PODs": 23, "Oct Cases": 5.00, "Oct PODs": 4, "New Aug PODs": 3, "New Sep PODs": 15, "New Oct PODs": 1, "Nov Cases": 4.33, "Nov PODs": 5, "New Nov PODs": 1, "Dec Cases": 10.08, "Dec PODs": 9, "New Dec PODs": 0},
    {"State": "OH", "YTD Cases": 53.25, "YTD PODs": 25, "Apr Cases": 4.25, "Apr PODs": 6, "May Cases": 3.08, "May PODs": 6, "Jun Cases": 6.42, "Jun PODs": 5, "Jul Cases": 4.50, "Jul PODs": 8, "Aug Cases": 1.58, "Aug PODs": 2, "Sep Cases": 5.17, "Sep PODs": 9, "Oct Cases": 2.58, "Oct PODs": 3, "New Aug PODs": 0, "New Sep PODs": 2, "New Oct PODs": 0, "Nov Cases": 6.83, "Nov PODs": 9, "New Nov PODs": 0, "Dec Cases": 2.92, "Dec PODs": 4, "New Dec PODs": 0},
    {"State": "CO", "YTD Cases": 51.67, "YTD PODs": 37, "Apr Cases": 2.42, "Apr PODs": 5, "May Cases": 4.42, "May PODs": 8, "Jun Cases": 6.08, "Jun PODs": 10, "Jul Cases": 11.08, "Jul PODs": 15, "Aug Cases": 9.08, "Aug PODs": 6, "Sep Cases": 1.00, "Sep PODs": 1, "Oct Cases": 4.33, "Oct PODs": 7, "New Aug PODs": 1, "New Sep PODs": 0, "New Oct PODs": 2, "Nov Cases": 4.08, "Nov PODs": 4, "New Nov PODs": 1, "Dec Cases": 3.00, "Dec PODs": 2, "New Dec PODs": 0},
    {"State": "KY", "YTD Cases": 46.25, "YTD PODs": 6, "Apr Cases": 1.00, "Apr PODs": 1, "May Cases": 6.00, "May PODs": 4, "Jun Cases": 17.00, "Jun PODs": 3, "Jul Cases": 6.00, "Jul PODs": 4, "Aug Cases": 1.00, "Aug PODs": 1, "Sep Cases": 2.00, "Sep PODs": 2, "Oct Cases": 1.00, "Oct PODs": 1, "New Aug PODs": 0, "New Sep PODs": 0, "New Oct PODs": 0, "Nov Cases": 8.25, "Nov PODs": 5, "New Nov PODs": 1, "Dec Cases": 1.00, "Dec PODs": 1, "New Dec PODs": 0},
    {"State": "MD", "YTD Cases": 42.00, "YTD PODs": 20, "Apr Cases": 4.00, "Apr PODs": 4, "May Cases": 3.00, "May PODs": 3, "Jun Cases": 2.00, "Jun PODs": 2, "Jul Cases": 3.00, "Jul PODs": 4, "Aug Cases": 3.00, "Aug PODs": 3, "Sep Cases": 2.00, "Sep PODs": 2, "Oct Cases": 4.00, "Oct PODs": 4, "New Aug PODs": 0, "New Sep PODs": 1, "New Oct PODs": 1, "Nov Cases": 5.00, "Nov PODs": 5, "New Nov PODs": 0, "Dec Cases": 2.00, "Dec PODs": 2, "New Dec PODs": 0},
    {"State": "AZ", "YTD Cases": 41.08, "YTD PODs": 11, "Apr Cases": 0.25, "Apr PODs": 1, "May Cases": 2.00, "May PODs": 2, "Jun Cases": 5.00, "Jun PODs": 2, "Jul Cases": 2.50, "Jul PODs": 3, "Aug Cases": 6.00, "Aug PODs": 4, "Sep Cases": 3.25, "Sep PODs": 4, "Oct Cases": 8.00, "Oct PODs": 3, "New Aug PODs": 1, "New Sep PODs": 2, "New Oct PODs": 0, "Nov Cases": 10.17, "Nov PODs": 6, "New Nov PODs": 0, "Dec Cases": 2.67, "Dec PODs": 3, "New Dec PODs": 2},
    {"State": "DE", "YTD Cases": 33.00, "YTD PODs": 16, "Apr Cases": 0.00, "Apr PODs": 0, "May Cases": 1.00, "May PODs": 1, "Jun Cases": 5.00, "Jun PODs": 2, "Jul Cases": 0.00, "Jul PODs": 0, "Aug Cases": 1.00, "Aug PODs": 1, "Sep Cases": 0.00, "Sep PODs": 0, "Oct Cases": 1.00, "Oct PODs": 1, "New Aug PODs": 0, "New Sep PODs": 0, "New Oct PODs": 0, "Nov Cases": 4.00, "Nov PODs": 2, "New Nov PODs": 0, "Dec Cases": 0.00, "Dec PODs": 0, "New Dec PODs": 0},
    {"State": "GA", "YTD Cases": 29.17, "YTD PODs": 26, "Apr Cases": 7.00, "Apr PODs": 2, "May Cases": 1.25, "May PODs": 2, "Jun Cases": 3.00, "Jun PODs": 2, "Jul Cases": 1.00, "Jul PODs": 1, "Aug Cases": 2.00, "Aug PODs": 2, "Sep Cases": 2.42, "Sep PODs": 5, "Oct Cases": 1.67, "Oct PODs": 5, "New Aug PODs": 0, "New Sep PODs": 4, "New Oct PODs": 4, "Nov Cases": 4.17, "Nov PODs": 7, "New Nov PODs": 4, "Dec Cases": 3.17, "Dec PODs": 6, "New Dec PODs": 4},
    {"State": "DC", "YTD Cases": 23.00, "YTD PODs": 7, "Apr Cases": 4.00, "Apr PODs": 3, "May Cases": 2.00, "May PODs": 2, "Jun Cases": 2.00, "Jun PODs": 2, "Jul Cases": 0.00, "Jul PODs": 0, "Aug Cases": 1.00, "Aug PODs": 1, "Sep Cases": 2.00, "Sep PODs": 2, "Oct Cases": 3.00, "Oct PODs": 3, "New Aug PODs": 0, "New Sep PODs": 1, "New Oct PODs": 1, "Nov Cases": 1.00, "Nov PODs": 1, "New Nov PODs": 0, "Dec Cases": 8.00, "Dec PODs": 4, "New Dec PODs": 1},
    {"State": "MN", "YTD Cases": 20.67, "YTD PODs": 13, "Apr Cases": 0.00, "Apr PODs": 0, "May Cases": 0.00, "May PODs": 0, "Jun Cases": 0.00, "Jun PODs": 0, "Jul Cases": 4.33, "Jul PODs": 5, "Aug Cases": 3.50, "Aug PODs": 3, "Sep Cases": 3.50, "Sep PODs": 6, "Oct Cases": 3.08, "Oct PODs": 4, "New Aug PODs": 3, "New Sep PODs": 3, "New Oct PODs": 2, "Nov Cases": 3.25, "Nov PODs": 5, "New Nov PODs": 0, "Dec Cases": 3.00, "Dec PODs": 3, "New Dec PODs": 0},
    {"State": "IN", "YTD Cases": 15.33, "YTD PODs": 11, "Apr Cases": 0.00, "Apr PODs": 0, "May Cases": 2.33, "May PODs": 4, "Jun Cases": 0.17, "Jun PODs": 2, "Jul Cases": 5.00, "Jul PODs": 2, "Aug Cases": 1.58, "Aug PODs": 5, "Sep Cases": 2.00, "Sep PODs": 2, "Oct Cases": 0.00, "Oct PODs": 0, "New Aug PODs": 4, "New Sep PODs": 2, "New Oct PODs": 0, "Nov Cases": 1.00, "Nov PODs": 1, "New Nov PODs": 0, "Dec Cases": 3.25, "Dec PODs": 2, "New Dec PODs": 0},
    {"State": "NV", "YTD Cases": 15.00, "YTD PODs": 4, "Apr Cases": 0.00, "Apr PODs": 0, "May Cases": 2.00, "May PODs": 2, "Jun Cases": 2.00, "Jun PODs": 2, "Jul Cases": 2.00, "Jul PODs": 2, "Aug Cases": 4.00, "Aug PODs": 3, "Sep Cases": 1.00, "Sep PODs": 1, "Oct Cases": 1.00, "Oct PODs": 1, "New Aug PODs": 1, "New Sep PODs": 0, "New Oct PODs": 0, "Nov Cases": 1.00, "Nov PODs": 1, "New Nov PODs": 0, "Dec Cases": 2.00, "Dec PODs": 2, "New Dec PODs": 0},
    {"State": "LA", "YTD Cases": 14.33, "YTD PODs": 14, "Apr Cases": 0.00, "Apr PODs": 0, "May Cases": 0.00, "May PODs": 0, "Jun Cases": 0.00, "Jun PODs": 0, "Jul Cases": 0.00, "Jul PODs": 0, "Aug Cases": 0.00, "Aug PODs": 0, "Sep Cases": 8.00, "Sep PODs": 8, "Oct Cases": 4.33, "Oct PODs": 6, "New Aug PODs": 0, "New Sep PODs": 8, "New Oct PODs": 6, "Nov Cases": 2.00, "Nov PODs": 1, "New Nov PODs": 0, "Dec Cases": 0.00, "Dec PODs": 0, "New Dec PODs": 0},
    {"State": "NM", "YTD Cases": 13.58, "YTD PODs": 13, "Apr Cases": 0.25, "Apr PODs": 3, "May Cases": 0.17, "May PODs": 1, "Jun Cases": 3.83, "Jun PODs": 5, "Jul Cases": 4.58, "Jul PODs": 4, "Aug Cases": 1.00, "Aug PODs": 1, "Sep Cases": 2.33, "Sep PODs": 3, "Oct Cases": 0.50, "Oct PODs": 1, "New Aug PODs": 1, "New Sep PODs": 2, "New Oct PODs": 0, "Nov Cases": 0.25, "Nov PODs": 1, "New Nov PODs": 0, "Dec Cases": 0.25, "Dec PODs": 1, "New Dec PODs": 0},
    {"State": "MO", "YTD Cases": 11.42, "YTD PODs": 6, "Apr Cases": 0.00, "Apr PODs": 0, "May Cases": 1.00, "May PODs": 1, "Jun Cases": 1.00, "Jun PODs": 1, "Jul Cases": 1.00, "Jul PODs": 1, "Aug Cases": 2.25, "Aug PODs": 3, "Sep Cases": 2.00, "Sep PODs": 2, "Oct Cases": 1.17, "Oct PODs": 2, "New Aug PODs": 3, "New Sep PODs": 0, "New Oct PODs": 1, "Nov Cases": 1.00, "Nov PODs": 1, "New Nov PODs": 0, "Dec Cases": 2.00, "Dec PODs": 2, "New Dec PODs": 1},
    {"State": "ME", "YTD Cases": 3.92, "YTD PODs": 6, "Apr Cases": 0.00, "Apr PODs": 0, "May Cases": 1.00, "May PODs": 1, "Jun Cases": 0.58, "Jun PODs": 1, "Jul Cases": 0.25, "Jul PODs": 1, "Aug Cases": 0.33, "Aug PODs": 1, "Sep Cases": 1.00, "Sep PODs": 1, "Oct Cases": 0.42, "Oct PODs": 2, "New Aug PODs": 0, "New Sep PODs": 1, "New Oct PODs": 2, "Nov Cases": 0.08, "Nov PODs": 1, "New Nov PODs": 1, "Dec Cases": 0.25, "Dec PODs": 1, "New Dec PODs": 1},
    {"State": "NE", "YTD Cases": 3.00, "YTD PODs": 7, "Apr Cases": 0.00, "Apr PODs": 0, "May Cases": 0.00, "May PODs": 0, "Jun Cases": 0.00, "Jun PODs": 0, "Jul Cases": 0.50, "Jul PODs": 1, "Aug Cases": 0.08, "Aug PODs": 1, "Sep Cases": 0.00, "Sep PODs": 0, "Oct Cases": 1.17, "Oct PODs": 3, "New Aug PODs": 1, "New Sep PODs": 0, "New Oct PODs": 3, "Nov Cases": 1.25, "Nov PODs": 3, "New Nov PODs": 2, "Dec Cases": 0.00, "Dec PODs": 0, "New Dec PODs": 0},
    {"State": "TN", "YTD Cases": 2.00, "YTD PODs": 1, "Apr Cases": 0.00, "Apr PODs": 0, "May Cases": 0.00, "May PODs": 0, "Jun Cases": 0.00, "Jun PODs": 0, "Jul Cases": 0.00, "Jul PODs": 0, "Aug Cases": 0.00, "Aug PODs": 0, "Sep Cases": 0.00, "Sep PODs": 0, "Oct Cases": 0.00, "Oct PODs": 0, "New Aug PODs": 0, "New Sep PODs": 0, "New Oct PODs": 0, "Nov Cases": 1.00, "Nov PODs": 1, "New Nov PODs": 1, "Dec Cases": 1.00, "Dec PODs": 1, "New Dec PODs": 0},
    {"State": "ID", "YTD Cases": 0.58, "YTD PODs": 1, "Apr Cases": 0.00, "Apr PODs": 0, "May Cases": 0.00, "May PODs": 0, "Jun Cases": 0.00, "Jun PODs": 0, "Jul Cases": 0.00, "Jul PODs": 0, "Aug Cases": 0.00, "Aug PODs": 0, "Sep Cases": 0.00, "Sep PODs": 0, "Oct Cases": 0.00, "Oct PODs": 0, "New Aug PODs": 0, "New Sep PODs": 0, "New Oct PODs": 0, "Nov Cases": 0.58, "Nov PODs": 1, "New Nov PODs": 1, "Dec Cases": 0.00, "Dec PODs": 0, "New Dec PODs": 0},
])

# Add change vs last month (Sep vs Aug) to state data
for df in [on_states, off_states]:
    df["MoM Chg"] = df["Sep Cases"] - df["Aug Cases"]

# Compute combined state totals
combined_states = pd.merge(
    on_states[["State", "YTD Cases", "YTD PODs"]].rename(columns={"YTD Cases": "On Cases", "YTD PODs": "On PODs"}),
    off_states[["State", "YTD Cases", "YTD PODs"]].rename(columns={"YTD Cases": "Off Cases", "YTD PODs": "Off PODs"}),
    on="State", how="outer",
).fillna(0)
combined_states["Total Cases"] = combined_states["On Cases"] + combined_states["Off Cases"]
combined_states["Total PODs"] = combined_states["On PODs"] + combined_states["Off PODs"]
combined_states = combined_states.sort_values("Total Cases", ascending=False).reset_index(drop=True)
top3_states = combined_states.head(3)

# ── SHIPMENTS DATA (from Payment Process Excel) ─────────────────────────────
# Revenue/credit memo data removed from dashboard per request.
ship_monthly_cases = pd.DataFrame([
    {"Month": "Dec '25", "Cases": 2302},
    {"Month": "Jan '26", "Cases": 1447},
    {"Month": "Feb '26", "Cases": 683},
    {"Month": "Mar '26", "Cases": 379},
    {"Month": "Apr '26", "Cases": 310},
    {"Month": "May '26", "Cases": 490},
    {"Month": "Jun '26", "Cases": 520},
    {"Month": "Jul '26", "Cases": 691},
    {"Month": "Aug '26", "Cases": 1318},
    {"Month": "Sep '26", "Cases": 557},
    {"Month": "Oct '26", "Cases": 610},
    {"Month": "Nov '26", "Cases": 609},
])

# Top accounts — chain data from Ethica 05.11.26 (samples removed)
top_accounts = pd.DataFrame([
    {"Account": "Total Wine & More", "Premise": "Off", "States": "Multi", "YTD Cases": 611.00, "YTD PODs": 148, "Apr Cases": 36.00, "May Cases": 86.00, "Jun Cases": 128.08, "Jul Cases": 93.75, "Aug Cases": 67.67, "Sep Cases": 85.00, "Oct Cases": 43.17},
    {"Account": "Eataly", "Premise": "On", "States": "CA, FL, IL, MA, NJ, NY, TX", "YTD Cases": 403.17, "YTD PODs": 14, "Apr Cases": 46.08, "May Cases": 60.00, "Jun Cases": 48.00, "Jul Cases": 65.00, "Aug Cases": 23.00, "Sep Cases": 47.08, "Oct Cases": 38.00},
    {"Account": "BevMo!", "Premise": "Off", "States": "CA", "YTD Cases": 368.00, "YTD PODs": 145, "Apr Cases": 9.00, "May Cases": 18.00, "Jun Cases": 36.00, "Jul Cases": 54.00, "Aug Cases": 33.00, "Sep Cases": 29.00, "Oct Cases": 38.00},
    {"Account": "Food Lion", "Premise": "Off", "States": "NC, SC, VA", "YTD Cases": 245.58, "YTD PODs": 368, "Apr Cases": 6.83, "May Cases": 45.67, "Jun Cases": 48.50, "Jul Cases": 23.17, "Aug Cases": 24.67, "Sep Cases": 13.33, "Oct Cases": 7.42},
    {"Account": "Wine.com", "Premise": "Off", "States": "CA, MA, NJ, NY, OH, TX", "YTD Cases": 216.92, "YTD PODs": 7, "Apr Cases": 15.00, "May Cases": 8.00, "Jun Cases": 19.00, "Jul Cases": 20.00, "Aug Cases": 19.00, "Sep Cases": 54.92, "Oct Cases": 47.00},
    {"Account": "Binny's", "Premise": "Off", "States": "IL", "YTD Cases": 204.08, "YTD PODs": 45, "Apr Cases": 14.25, "May Cases": 29.00, "Jun Cases": 17.00, "Jul Cases": 56.08, "Aug Cases": 16.00, "Sep Cases": 18.00, "Oct Cases": 11.08},
    {"Account": "Trader Joe's", "Premise": "Off", "States": "KY, NC, SC", "YTD Cases": 164.00, "YTD PODs": 16, "Apr Cases": 2.00, "May Cases": 26.00, "Jun Cases": 44.00, "Jul Cases": 26.00, "Aug Cases": 25.00, "Sep Cases": 28.00, "Oct Cases": 13.00},
    {"Account": "Albertsons Warehouse", "Premise": "Off", "States": "CA", "YTD Cases": 144.00, "YTD PODs": 1, "Apr Cases": 22.00, "May Cases": 11.00, "Jun Cases": 11.00, "Jul Cases": 11.00, "Aug Cases": 11.00, "Sep Cases": 22.00, "Oct Cases": 11.00},
    {"Account": "Gary's Wine", "Premise": "Off", "States": "NJ", "YTD Cases": 78.00, "YTD PODs": 3, "Apr Cases": 1.00, "May Cases": 1.00, "Jun Cases": 1.00, "Jul Cases": 0, "Aug Cases": 1.00, "Sep Cases": 0, "Oct Cases": 1.00},
    {"Account": "Milam's Markets", "Premise": "Off", "States": "FL", "YTD Cases": 72.00, "YTD PODs": 6, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 0, "Oct Cases": 0},
    {"Account": "Stew Leonard's Wines", "Premise": "Off", "States": "CT, NY", "YTD Cases": 59.00, "YTD PODs": 5, "Apr Cases": 2.00, "May Cases": 1.00, "Jun Cases": 1.00, "Jul Cases": 3.00, "Aug Cases": 1.00, "Sep Cases": 2.00, "Oct Cases": 2.00},
    {"Account": "Trader Joe's Warehouse", "Premise": "Off", "States": "FL", "YTD Cases": 56.00, "YTD PODs": 1, "Apr Cases": 0, "May Cases": 56.00, "Jun Cases": 0, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 0, "Oct Cases": 0},
    {"Account": "Stew Leonard's", "Premise": "Off", "States": "NJ", "YTD Cases": 43.00, "YTD PODs": 2, "Apr Cases": 4.00, "May Cases": 1.00, "Jun Cases": 3.00, "Jul Cases": 2.00, "Aug Cases": 3.00, "Sep Cases": 0, "Oct Cases": 1.00},
    {"Account": "Capital One Lounge", "Premise": "On", "States": "CO, NV, NY, VA", "YTD Cases": 38.17, "YTD PODs": 4, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 28.17, "Oct Cases": 10.00},
    {"Account": "True Food Kitchen", "Premise": "On", "States": "Multi", "YTD Cases": 37.00, "YTD PODs": 24, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 0, "Aug Cases": 6.00, "Sep Cases": 0, "Oct Cases": 31.00},
    {"Account": "Harris Teeter", "Premise": "Off", "States": "FL, NC, SC", "YTD Cases": 32.50, "YTD PODs": 30, "Apr Cases": 0.25, "May Cases": 0.50, "Jun Cases": 3.33, "Jul Cases": 4.00, "Aug Cases": 5.25, "Sep Cases": 13.75, "Oct Cases": 5.42},
    {"Account": "H-E-B Central Market", "Premise": "Off", "States": "TX", "YTD Cases": 31.42, "YTD PODs": 6, "Apr Cases": 2.25, "May Cases": 4.00, "Jun Cases": 2.00, "Jul Cases": 8.00, "Aug Cases": 6.00, "Sep Cases": 4.00, "Oct Cases": 4.00},
    {"Account": "Bottle King", "Premise": "Off", "States": "NJ", "YTD Cases": 29.00, "YTD PODs": 12, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 12.00, "Jul Cases": 7.00, "Aug Cases": 1.00, "Sep Cases": 6.00, "Oct Cases": 3.00},
    {"Account": "Specs Warehouse", "Premise": "Off", "States": "TX", "YTD Cases": 28.00, "YTD PODs": 1, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 12.00, "Oct Cases": 16.00},
    {"Account": "Haggen Food & Pharmacy", "Premise": "Off", "States": "WA", "YTD Cases": 25.00, "YTD PODs": 14, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 0, "Aug Cases": 1.00, "Sep Cases": 21.00, "Oct Cases": 3.00},
    {"Account": "VIN Chicago", "Premise": "Off", "States": "IL", "YTD Cases": 20.17, "YTD PODs": 2, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 0, "Oct Cases": 0},
    {"Account": "BevMax", "Premise": "Off", "States": "CT", "YTD Cases": 20.00, "YTD PODs": 12, "Apr Cases": 3.00, "May Cases": 1.00, "Jun Cases": 2.00, "Jul Cases": 2.00, "Aug Cases": 1.00, "Sep Cases": 0, "Oct Cases": 2.00},
    {"Account": "Greens Discount Beverage Store", "Premise": "Off", "States": "SC", "YTD Cases": 20.00, "YTD PODs": 5, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 8.00, "Oct Cases": 12.00},
    {"Account": "Spec's Wine & Spirits", "Premise": "Off", "States": "TX", "YTD Cases": 17.08, "YTD PODs": 9, "Apr Cases": 2.08, "May Cases": 0, "Jun Cases": 3.00, "Jul Cases": 1.00, "Aug Cases": 1.00, "Sep Cases": 0, "Oct Cases": 3.00},
    {"Account": "Eataly", "Premise": "Off", "States": "MA", "YTD Cases": 16.00, "YTD PODs": 1, "Apr Cases": 0, "May Cases": 2.00, "Jun Cases": 5.00, "Jul Cases": 2.00, "Aug Cases": 3.00, "Sep Cases": 2.00, "Oct Cases": 2.00},
])

# State-level top accounts for key 6 states (CA, TX, FL, NY, NJ, IL) — as of 7/31/26 (samples removed)
state_top_accounts = pd.DataFrame([
    # CA
    {"State": "CA", "Account": "BevMo!", "Premise": "Off", "YTD Cases": 368.00, "YTD PODs": 145, "Apr Cases": 9.00, "May Cases": 18.00, "Jun Cases": 36.00, "Jul Cases": 54.00, "Aug Cases": 33.00, "Sep Cases": 29.00, "Oct Cases": 38.00},
    {"State": "CA", "Account": "Albertsons Warehouse", "Premise": "Off", "YTD Cases": 144.00, "YTD PODs": 1, "Apr Cases": 22.00, "May Cases": 11.00, "Jun Cases": 11.00, "Jul Cases": 11.00, "Aug Cases": 11.00, "Sep Cases": 22.00, "Oct Cases": 11.00},
    {"State": "CA", "Account": "Total Wine & More", "Premise": "Off", "YTD Cases": 100.08, "YTD PODs": 16, "Apr Cases": 5.00, "May Cases": 11.00, "Jun Cases": 35.08, "Jul Cases": 6.00, "Aug Cases": 7.00, "Sep Cases": 16.00, "Oct Cases": 9.00},
    {"State": "CA", "Account": "Eataly", "Premise": "On", "YTD Cases": 86.00, "YTD PODs": 2, "Apr Cases": 4.00, "May Cases": 14.00, "Jun Cases": 9.00, "Jul Cases": 8.00, "Aug Cases": 6.00, "Sep Cases": 13.00, "Oct Cases": 14.00},
    {"State": "CA", "Account": "Wine.com", "Premise": "Off", "YTD Cases": 62.00, "YTD PODs": 2, "Apr Cases": 5.00, "May Cases": 2.00, "Jun Cases": 4.00, "Jul Cases": 4.00, "Aug Cases": 3.00, "Sep Cases": 2.00, "Oct Cases": 35.00},
    {"State": "CA", "Account": "Oliver's Market", "Premise": "Off", "YTD Cases": 16.00, "YTD PODs": 4, "Apr Cases": 0, "May Cases": 1.00, "Jun Cases": 0, "Jul Cases": 1.00, "Aug Cases": 0, "Sep Cases": 2.00, "Oct Cases": 1.00},
    {"State": "CA", "Account": "Pavilions", "Premise": "Off", "YTD Cases": 15.00, "YTD PODs": 2, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 0, "Oct Cases": 14.00},
    {"State": "CA", "Account": "Sodexo Live!", "Premise": "On", "YTD Cases": 13.00, "YTD PODs": 1, "Apr Cases": 0, "May Cases": 3.00, "Jun Cases": 0, "Jul Cases": 3.00, "Aug Cases": 5.00, "Sep Cases": 2.00, "Oct Cases": 0},
    {"State": "CA", "Account": "Buona Forchetta", "Premise": "On", "YTD Cases": 12.00, "YTD PODs": 4, "Apr Cases": 0, "May Cases": 9.00, "Jun Cases": 0, "Jul Cases": 2.00, "Aug Cases": 0, "Sep Cases": 0, "Oct Cases": 1.00},
    {"State": "CA", "Account": "True Food Kitchen", "Premise": "On", "YTD Cases": 8.00, "YTD PODs": 5, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 0, "Oct Cases": 8.00},
    {"State": "CA", "Account": "ClubProcure", "Premise": "On", "YTD Cases": 3.25, "YTD PODs": 3, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 2.00, "Jul Cases": 0, "Aug Cases": 0.25, "Sep Cases": 0, "Oct Cases": 0},
    {"State": "CA", "Account": "Troon Golf", "Premise": "On", "YTD Cases": 3.00, "YTD PODs": 1, "Apr Cases": 0, "May Cases": 2.00, "Jun Cases": 0, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 0, "Oct Cases": 0},
    {"State": "CA", "Account": "Invited", "Premise": "On", "YTD Cases": 3.00, "YTD PODs": 1, "Apr Cases": 0, "May Cases": 1.00, "Jun Cases": 0, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 0, "Oct Cases": 0},
    # TX
    {"State": "TX", "Account": "Total Wine & More", "Premise": "Off", "YTD Cases": 63.75, "YTD PODs": 17, "Apr Cases": 1.08, "May Cases": 10.67, "Jun Cases": 14.50, "Jul Cases": 25.17, "Aug Cases": 0.17, "Sep Cases": 3.17, "Oct Cases": 3.00},
    {"State": "TX", "Account": "Eataly", "Premise": "On", "YTD Cases": 39.00, "YTD PODs": 2, "Apr Cases": 7.00, "May Cases": 5.00, "Jun Cases": 4.00, "Jul Cases": 6.00, "Aug Cases": 2.00, "Sep Cases": 7.00, "Oct Cases": 4.00},
    {"State": "TX", "Account": "H-E-B Central Market", "Premise": "Off", "YTD Cases": 31.42, "YTD PODs": 6, "Apr Cases": 2.25, "May Cases": 4.00, "Jun Cases": 2.00, "Jul Cases": 8.00, "Aug Cases": 6.00, "Sep Cases": 4.00, "Oct Cases": 4.00},
    {"State": "TX", "Account": "Specs Warehouse", "Premise": "Off", "YTD Cases": 28.00, "YTD PODs": 1, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 12.00, "Oct Cases": 16.00},
    {"State": "TX", "Account": "Wine.com", "Premise": "Off", "YTD Cases": 23.00, "YTD PODs": 1, "Apr Cases": 3.00, "May Cases": 2.00, "Jun Cases": 2.00, "Jul Cases": 0, "Aug Cases": 1.00, "Sep Cases": 7.00, "Oct Cases": 3.00},
    {"State": "TX", "Account": "Spec's Wine & Spirits", "Premise": "Off", "YTD Cases": 17.08, "YTD PODs": 9, "Apr Cases": 2.08, "May Cases": 0, "Jun Cases": 3.00, "Jul Cases": 1.00, "Aug Cases": 1.00, "Sep Cases": 0, "Oct Cases": 3.00},
    {"State": "TX", "Account": "Spec's Wholesale", "Premise": "Off", "YTD Cases": 12.17, "YTD PODs": 2, "Apr Cases": 2.00, "May Cases": 1.00, "Jun Cases": 2.00, "Jul Cases": 1.00, "Aug Cases": 2.00, "Sep Cases": 1.00, "Oct Cases": 0},
    {"State": "TX", "Account": "Miraval", "Premise": "On", "YTD Cases": 4.00, "YTD PODs": 1, "Apr Cases": 2.00, "May Cases": 0, "Jun Cases": 2.00, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 0, "Oct Cases": 0},
    {"State": "TX", "Account": "True Food Kitchen", "Premise": "On", "YTD Cases": 4.00, "YTD PODs": 3, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 0, "Oct Cases": 4.00},
    {"State": "TX", "Account": "Liquorland", "Premise": "Off", "YTD Cases": 3.00, "YTD PODs": 2, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 0, "Oct Cases": 0},
    {"State": "TX", "Account": "Royal Blue Grocery", "Premise": "Off", "YTD Cases": 1.00, "YTD PODs": 1, "Apr Cases": 1.00, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 0, "Oct Cases": 0},
    {"State": "TX", "Account": "Aloft Hotels", "Premise": "On", "YTD Cases": 0.17, "YTD PODs": 1, "Apr Cases": 0.08, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 0.08, "Aug Cases": 0, "Sep Cases": 0, "Oct Cases": 0},
    # FL
    {"State": "FL", "Account": "Total Wine & More", "Premise": "Off", "YTD Cases": 111.25, "YTD PODs": 32, "Apr Cases": 4.75, "May Cases": 16.42, "Jun Cases": 18.58, "Jul Cases": 16.50, "Aug Cases": 12.50, "Sep Cases": 18.42, "Oct Cases": 7.17},
    {"State": "FL", "Account": "Milam's Markets", "Premise": "Off", "YTD Cases": 72.00, "YTD PODs": 6, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 0, "Oct Cases": 0},
    {"State": "FL", "Account": "Trader Joe's Warehouse", "Premise": "Off", "YTD Cases": 56.00, "YTD PODs": 1, "Apr Cases": 0, "May Cases": 56.00, "Jun Cases": 0, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 0, "Oct Cases": 0},
    {"State": "FL", "Account": "Eataly", "Premise": "On", "YTD Cases": 17.08, "YTD PODs": 3, "Apr Cases": 0.08, "May Cases": 2.00, "Jun Cases": 2.00, "Jul Cases": 3.00, "Aug Cases": 3.00, "Sep Cases": 2.00, "Oct Cases": 2.00},
    {"State": "FL", "Account": "Gopuff", "Premise": "Off", "YTD Cases": 12.00, "YTD PODs": 6, "Apr Cases": 0, "May Cases": 1.00, "Jun Cases": 1.00, "Jul Cases": 2.00, "Aug Cases": 2.00, "Sep Cases": 0, "Oct Cases": 0},
    {"State": "FL", "Account": "Amex Centurion Lounge", "Premise": "On", "YTD Cases": 8.00, "YTD PODs": 1, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 6.00, "Aug Cases": 2.00, "Sep Cases": 0, "Oct Cases": 0},
    {"State": "FL", "Account": "True Food Kitchen", "Premise": "On", "YTD Cases": 5.00, "YTD PODs": 5, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 0, "Oct Cases": 5.00},
    {"State": "FL", "Account": "Shores", "Premise": "Off", "YTD Cases": 4.00, "YTD PODs": 4, "Apr Cases": 4.00, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 0, "Oct Cases": 0},
    {"State": "FL", "Account": "Doris Italian Market", "Premise": "Off", "YTD Cases": 3.33, "YTD PODs": 2, "Apr Cases": 1.00, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 0.17, "Aug Cases": 1.00, "Sep Cases": 0, "Oct Cases": 0.17},
    {"State": "FL", "Account": "Soho House", "Premise": "On", "YTD Cases": 1.83, "YTD PODs": 1, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 0, "Oct Cases": 0},
    {"State": "FL", "Account": "Rally Gulf Coast Market", "Premise": "Off", "YTD Cases": 1.00, "YTD PODs": 1, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 0, "Oct Cases": 1.00},
    {"State": "FL", "Account": "Bice Ristorante", "Premise": "On", "YTD Cases": 1.00, "YTD PODs": 1, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 1.00, "Aug Cases": 0, "Sep Cases": 0, "Oct Cases": 0},
    {"State": "FL", "Account": "Harris Teeter", "Premise": "Off", "YTD Cases": 0.42, "YTD PODs": 1, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 0, "Aug Cases": 0.42, "Sep Cases": 0, "Oct Cases": 0},
    # NY
    {"State": "NY", "Account": "Wine.com", "Premise": "Off", "YTD Cases": 93.00, "YTD PODs": 1, "Apr Cases": 5.00, "May Cases": 3.00, "Jun Cases": 5.00, "Jul Cases": 13.00, "Aug Cases": 10.00, "Sep Cases": 36.00, "Oct Cases": 7.00},
    {"State": "NY", "Account": "Eataly", "Premise": "On", "YTD Cases": 92.00, "YTD PODs": 4, "Apr Cases": 9.00, "May Cases": 19.00, "Jun Cases": 10.00, "Jul Cases": 19.00, "Aug Cases": 2.00, "Sep Cases": 12.00, "Oct Cases": 10.00},
    {"State": "NY", "Account": "Stew Leonard's Wines", "Premise": "Off", "YTD Cases": 35.00, "YTD PODs": 2, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 1.00, "Aug Cases": 1.00, "Sep Cases": 1.00, "Oct Cases": 2.00},
    {"State": "NY", "Account": "Total Wine & More", "Premise": "Off", "YTD Cases": 24.00, "YTD PODs": 1, "Apr Cases": 3.00, "May Cases": 2.00, "Jun Cases": 4.00, "Jul Cases": 5.00, "Aug Cases": 2.00, "Sep Cases": 2.00, "Oct Cases": 3.00},
    {"State": "NY", "Account": "Capital One Lounge", "Premise": "On", "YTD Cases": 20.17, "YTD PODs": 1, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 14.17, "Oct Cases": 6.00},
    {"State": "NY", "Account": "Moxy Hotels", "Premise": "On", "YTD Cases": 13.00, "YTD PODs": 2, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 11.00, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 2.00, "Oct Cases": 0},
    {"State": "NY", "Account": "Freehand", "Premise": "On", "YTD Cases": 12.00, "YTD PODs": 1, "Apr Cases": 2.00, "May Cases": 2.00, "Jun Cases": 2.00, "Jul Cases": 1.00, "Aug Cases": 2.00, "Sep Cases": 1.00, "Oct Cases": 1.00},
    {"State": "NY", "Account": "Virgin Hotels", "Premise": "On", "YTD Cases": 3.00, "YTD PODs": 1, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 0, "Oct Cases": 3.00},
    {"State": "NY", "Account": "1 Hotel", "Premise": "On", "YTD Cases": 3.00, "YTD PODs": 1, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 0, "Oct Cases": 3.00},
    {"State": "NY", "Account": "Hilton", "Premise": "On", "YTD Cases": 2.00, "YTD PODs": 2, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 0, "Aug Cases": 1.00, "Sep Cases": 0, "Oct Cases": 0},
    {"State": "NY", "Account": "Sonesta", "Premise": "On", "YTD Cases": 1.00, "YTD PODs": 1, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 0, "Oct Cases": 1.00},
    {"State": "NY", "Account": "ClubProcure", "Premise": "On", "YTD Cases": 1.00, "YTD PODs": 1, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 1.00, "Aug Cases": 0, "Sep Cases": 0, "Oct Cases": 0},
    {"State": "NY", "Account": "Hard Rock Hotel", "Premise": "On", "YTD Cases": 1.00, "YTD PODs": 1, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 0, "Oct Cases": 1.00},
    # NJ
    {"State": "NJ", "Account": "Gary's Wine & Marketplace", "Premise": "Off", "YTD Cases": 78.00, "YTD PODs": 3, "Apr Cases": 1.00, "May Cases": 1.00, "Jun Cases": 1.00, "Jul Cases": 0, "Aug Cases": 1.00, "Sep Cases": 0, "Oct Cases": 1.00},
    {"State": "NJ", "Account": "Total Wine & More", "Premise": "Off", "YTD Cases": 47.00, "YTD PODs": 7, "Apr Cases": 2.00, "May Cases": 8.00, "Jun Cases": 7.00, "Jul Cases": 8.00, "Aug Cases": 2.00, "Sep Cases": 7.00, "Oct Cases": 3.00},
    {"State": "NJ", "Account": "Stew Leonard's", "Premise": "Off", "YTD Cases": 43.00, "YTD PODs": 2, "Apr Cases": 4.00, "May Cases": 1.00, "Jun Cases": 3.00, "Jul Cases": 2.00, "Aug Cases": 3.00, "Sep Cases": 0, "Oct Cases": 1.00},
    {"State": "NJ", "Account": "Eataly", "Premise": "On", "YTD Cases": 37.08, "YTD PODs": 1, "Apr Cases": 2.00, "May Cases": 4.00, "Jun Cases": 4.00, "Jul Cases": 6.00, "Aug Cases": 4.00, "Sep Cases": 4.08, "Oct Cases": 5.00},
    {"State": "NJ", "Account": "Bottle King", "Premise": "Off", "YTD Cases": 29.00, "YTD PODs": 12, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 12.00, "Jul Cases": 7.00, "Aug Cases": 1.00, "Sep Cases": 6.00, "Oct Cases": 3.00},
    {"State": "NJ", "Account": "Wine.com", "Premise": "Off", "YTD Cases": 20.00, "YTD PODs": 1, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 5.00, "Jul Cases": 2.00, "Aug Cases": 5.00, "Sep Cases": 3.00, "Oct Cases": 1.00},
    {"State": "NJ", "Account": "ShopRite Liquors", "Premise": "Off", "YTD Cases": 16.00, "YTD PODs": 6, "Apr Cases": 0, "May Cases": 1.00, "Jun Cases": 0, "Jul Cases": 1.00, "Aug Cases": 1.00, "Sep Cases": 2.00, "Oct Cases": 0},
    {"State": "NJ", "Account": "ShopRite Wines & Spirits", "Premise": "Off", "YTD Cases": 10.00, "YTD PODs": 4, "Apr Cases": 0, "May Cases": 3.00, "Jun Cases": 1.00, "Jul Cases": 0, "Aug Cases": 1.00, "Sep Cases": 2.00, "Oct Cases": 0},
    {"State": "NJ", "Account": "Canal's Liquor", "Premise": "Off", "YTD Cases": 4.00, "YTD PODs": 2, "Apr Cases": 0, "May Cases": 1.00, "Jun Cases": 0, "Jul Cases": 1.00, "Aug Cases": 0, "Sep Cases": 0, "Oct Cases": 0},
    {"State": "NJ", "Account": "Bourbon Street Wine & Spirits", "Premise": "Off", "YTD Cases": 3.00, "YTD PODs": 1, "Apr Cases": 1.00, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 0, "Aug Cases": 1.00, "Sep Cases": 0, "Oct Cases": 0},
    {"State": "NJ", "Account": "Home Liquors", "Premise": "Off", "YTD Cases": 2.00, "YTD PODs": 1, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 1.00, "Aug Cases": 1.00, "Sep Cases": 0, "Oct Cases": 0},
    {"State": "NJ", "Account": "Joe Canals Discount Liquor", "Premise": "Off", "YTD Cases": 2.00, "YTD PODs": 1, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 1.00, "Aug Cases": 0, "Sep Cases": 0, "Oct Cases": 0},
    {"State": "NJ", "Account": "ShopRite", "Premise": "Off", "YTD Cases": 2.00, "YTD PODs": 2, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 0, "Oct Cases": 0},
    # IL
    {"State": "IL", "Account": "Binny's Beverage Depot", "Premise": "Off", "YTD Cases": 204.08, "YTD PODs": 45, "Apr Cases": 14.25, "May Cases": 29.00, "Jun Cases": 17.00, "Jul Cases": 56.08, "Aug Cases": 16.00, "Sep Cases": 18.00, "Oct Cases": 11.08},
    {"State": "IL", "Account": "Eataly (Brew Pub, Chicago)", "Premise": "On", "YTD Cases": 118.00, "YTD PODs": 1, "Apr Cases": 20.00, "May Cases": 15.00, "Jun Cases": 14.00, "Jul Cases": 23.00, "Aug Cases": 4.00, "Sep Cases": 7.00, "Oct Cases": 3.00},
    {"State": "IL", "Account": "VIN Chicago", "Premise": "Off", "YTD Cases": 20.17, "YTD PODs": 2, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 0, "Oct Cases": 0},
    {"State": "IL", "Account": "Midtown Athletic Club", "Premise": "On", "YTD Cases": 4.33, "YTD PODs": 1, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 4.33, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 0, "Oct Cases": 0},
    {"State": "IL", "Account": "Heinen's", "Premise": "Off", "YTD Cases": 3.00, "YTD PODs": 1, "Apr Cases": 1.00, "May Cases": 0, "Jun Cases": 1.00, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 0, "Oct Cases": 0},
    {"State": "IL", "Account": "Go Grocer", "Premise": "Off", "YTD Cases": 2.00, "YTD PODs": 1, "Apr Cases": 0, "May Cases": 1.00, "Jun Cases": 0, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 0, "Oct Cases": 0},
    {"State": "IL", "Account": "True Food Kitchen", "Premise": "On", "YTD Cases": 2.00, "YTD PODs": 1, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 0, "Oct Cases": 2.00},
    {"State": "IL", "Account": "ClubProcure", "Premise": "On", "YTD Cases": 1.50, "YTD PODs": 6, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 0.33, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 0, "Oct Cases": 0},
    {"State": "IL", "Account": "Garfield's Beverage Warehouse", "Premise": "Off", "YTD Cases": 1.08, "YTD PODs": 2, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 0.08, "Oct Cases": 0},
    {"State": "IL", "Account": "South Loop Market", "Premise": "Off", "YTD Cases": 1.00, "YTD PODs": 1, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 1.00, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 0, "Oct Cases": 0},
    {"State": "IL", "Account": "Foxtrot", "Premise": "Off", "YTD Cases": 0.42, "YTD PODs": 4, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 0, "Oct Cases": 0},
    {"State": "IL", "Account": "Armanetti Beverage Mart", "Premise": "Off", "YTD Cases": 0.25, "YTD PODs": 1, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 0.25, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 0, "Oct Cases": 0},
    {"State": "IL", "Account": "Whole Foods Market", "Premise": "Off", "YTD Cases": 0.17, "YTD PODs": 2, "Apr Cases": 0, "May Cases": 0, "Jun Cases": 0, "Jul Cases": 0, "Aug Cases": 0, "Sep Cases": 0, "Oct Cases": 0.17},
])

# Top 15 Restaurants/Bars (clean — samples removed) from latest tab
top_restaurants_bars = pd.DataFrame([
    {"Rank": 1, "Restaurant": "Eataly (brew Pub)", "City": "Chicago", "State": "IL", "Chain": "EATALY", "Channel": "Restaurant", "YTD Cases": 118.00, "Apr": 20.00, "May": 15.00, "Jun": 14.00, "Jul": 23.00, "Aug": 4.00, "Sep": 7.00, "Oct": 3.00},
    {"Rank": 2, "Restaurant": "Eataly", "City": "Los Angeles", "State": "CA", "Chain": "EATALY", "Channel": "Restaurant", "YTD Cases": 48.00, "Apr": 4.00, "May": 5.00, "Jun": 6.00, "Jul": 4.00, "Aug": 5.00, "Sep": 11.00, "Oct": 10.00},
    {"Rank": 3, "Restaurant": "Eataly Vino NYC Eataly Vino", "City": "New York", "State": "NY", "Chain": "EATALY", "Channel": "Restaurant", "YTD Cases": 41.00, "Apr": 3.00, "May": 9.00, "Jun": 10.00, "Jul": 10.00, "Aug": 1.00, "Sep": 3.00, "Oct": 3.00},
    {"Rank": 4, "Restaurant": "Eataly", "City": "Santa Clara", "State": "CA", "Chain": "EATALY", "Channel": "Restaurant", "YTD Cases": 38.00, "Apr": 0, "May": 9.00, "Jun": 3.00, "Jul": 4.00, "Aug": 1.00, "Sep": 2.00, "Oct": 4.00},
    {"Rank": 5, "Restaurant": "Eataly (shop)", "City": "Dallas", "State": "TX", "Chain": "EATALY", "Channel": "Restaurant", "YTD Cases": 26.00, "Apr": 6.00, "May": 3.00, "Jun": 3.00, "Jul": 5.00, "Aug": 1.00, "Sep": 5.00, "Oct": 3.00},
    {"Rank": 6, "Restaurant": "Eataly", "City": "New York", "State": "NY", "Chain": "EATALY", "Channel": "Restaurant", "YTD Cases": 24.00, "Apr": 0, "May": 5.00, "Jun": 0, "Jul": 6.00, "Aug": 0, "Sep": 5.00, "Oct": 3.00},
    {"Rank": 7, "Restaurant": "Tav New York Operation Service", "City": "Jamaica", "State": "NY", "Chain": "CAPITAL ONE LOUNGE", "Channel": "Bar/Tavern", "YTD Cases": 20.17, "Apr": 0, "May": 0, "Jun": 0, "Jul": 0, "Aug": 0, "Sep": 14.17, "Oct": 6.00},
    {"Rank": 8, "Restaurant": "Vesta", "City": "Redwood City", "State": "CA", "Chain": "(independent)", "Channel": "Restaurant", "YTD Cases": 20.00, "Apr": 0, "May": 4.00, "Jun": 3.00, "Jul": 8.00, "Aug": 0, "Sep": 0, "Oct": 5.00},
    {"Rank": 9, "Restaurant": "Enoteca LA Storia", "City": "Los Gatos", "State": "CA", "Chain": "(independent)", "Channel": "Bar/Tavern", "YTD Cases": 19.00, "Apr": 4.00, "May": 0, "Jun": 4.00, "Jul": 2.00, "Aug": 3.00, "Sep": 4.00, "Oct": 2.00},
    {"Rank": 10, "Restaurant": "Eataly NYC Flatiron", "City": "New York", "State": "NY", "Chain": "EATALY", "Channel": "Restaurant", "YTD Cases": 19.00, "Apr": 4.00, "May": 3.00, "Jun": 0, "Jul": 3.00, "Aug": 0, "Sep": 3.00, "Oct": 3.00},
    {"Rank": 11, "Restaurant": "Pizzeria Portofino", "City": "Chicago", "State": "IL", "Chain": "(independent)", "Channel": "Restaurant", "YTD Cases": 19.00, "Apr": 0, "May": 1.00, "Jun": 4.00, "Jul": 4.00, "Aug": 3.00, "Sep": 3.00, "Oct": 4.00},
    {"Rank": 12, "Restaurant": "Fino All Is Well Good As Gold", "City": "Denver", "State": "CO", "Chain": "(independent)", "Channel": "Restaurant", "YTD Cases": 16.50, "Apr": 3.00, "May": 2.00, "Jun": 2.00, "Jul": 1.00, "Aug": 2.00, "Sep": 1.00, "Oct": 2.00},
    {"Rank": 13, "Restaurant": "Marvito", "City": "West Hollywood", "State": "CA", "Chain": "(independent)", "Channel": "Restaurant", "YTD Cases": 15.00, "Apr": 5.00, "May": 0, "Jun": 0, "Jul": 0, "Aug": 0, "Sep": 2.00, "Oct": 0},
    {"Rank": 14, "Restaurant": "Alta Calidad", "City": "Brooklyn", "State": "NY", "Chain": "(independent)", "Channel": "Restaurant", "YTD Cases": 14.00, "Apr": 0, "May": 0, "Jun": 3.00, "Jul": 2.00, "Aug": 3.00, "Sep": 0, "Oct": 0},
    {"Rank": 15, "Restaurant": "Eataly - 1st Flr", "City": "Boston", "State": "MA", "Chain": "EATALY", "Channel": "Bar/Tavern", "YTD Cases": 14.00, "Apr": 4.00, "May": 1.00, "Jun": 5.00, "Jul": 0, "Aug": 2.00, "Sep": 2.00, "Oct": 0},
])

# NEW PODs added this past week (week ending 12/11/2026)
new_pods_week = pd.DataFrame([
    # ON-PREMISE (12 new)
    {"Account": "Caffe Ducali", "City": "Winchester", "State": "MA", "Premise": "On", "Chain": "(indep)", "Channel": "Bar/Tavern", "Cases": 1},
    {"Account": "Citrus Club", "City": "Orlando", "State": "FL", "Premise": "On", "Chain": "Invited", "Channel": "Golf/ Country Club", "Cases": 1},
    {"Account": "Dream Displacement Llc", "City": "Brooklyn", "State": "NY", "Premise": "On", "Chain": "Unverifiable", "Channel": "Golf/ Country Club", "Cases": 1},
    {"Account": "Industry Kitchen", "City": "New York", "State": "NY", "Premise": "On", "Chain": "(indep)", "Channel": "Restaurant", "Cases": 1},
    {"Account": "Justa Pasta Co", "City": "Portland", "State": "OR", "Premise": "On", "Chain": "(indep)", "Channel": "Restaurant", "Cases": 1},
    {"Account": "Peppi S Pizzeria & Cafe", "City": "Naples", "State": "FL", "Premise": "On", "Chain": "(indep)", "Channel": "Restaurant", "Cases": 1},
    {"Account": "Ruth S Chris Steakhouse-Hyatt", "City": "St Louis", "State": "MO", "Premise": "On", "Chain": "Ruths Chris Steak House", "Channel": "Restaurant", "Cases": 1},
    {"Account": "Unwine D On-Prem", "City": "San Francisco", "State": "CA", "Premise": "On", "Chain": "(indep)", "Channel": "Bar/Tavern", "Cases": 1},
    {"Account": "Valley People", "City": "Fall City", "State": "WA", "Premise": "On", "Chain": "(indep)", "Channel": "Bar/Tavern", "Cases": 1},
    {"Account": "Volo/Oxford", "City": "Oxford", "State": "CT", "Premise": "On", "Chain": "(indep)", "Channel": "Restaurant", "Cases": 1},
    {"Account": "Carpaccio", "City": "Bal Harbour", "State": "FL", "Premise": "On", "Chain": "(indep)", "Channel": "Restaurant", "Cases": 0.50},
    {"Account": "Pharoah s", "City": "Cameron", "State": "NC", "Premise": "On", "Chain": "(indep)", "Channel": "Restaurant", "Cases": 0.42},
    # OFF-PREMISE (9 new)
    {"Account": "Peppinos Liquors & Wines", "City": "Brooklyn", "State": "NY", "Premise": "Off", "Chain": "(indep)", "Channel": "Liquor/Package Store", "Cases": 1},
    {"Account": "Pina Wine & Spirits", "City": "Liberty", "State": "MO", "Premise": "Off", "Chain": "Pina Wine & Spirits", "Channel": "Liquor/Package Store", "Cases": 1},
    {"Account": "Port To Port Wine & Spirits", "City": "Northport", "State": "NY", "Premise": "Off", "Chain": "(indep)", "Channel": "Liquor/Package Store", "Cases": 1},
    {"Account": "Doris Itln Market/Bakery", "City": "Boca Raton", "State": "FL", "Premise": "Off", "Chain": "Doris Italian Market", "Channel": "Supermarket", "Cases": 0.50},
    {"Account": "Food Lion #0418", "City": "Yorktown", "State": "VA", "Premise": "Off", "Chain": "Food Lion", "Channel": "Supermarket", "Cases": 0.50},
    {"Account": "Ingles #098", "City": "Blairsville", "State": "GA", "Premise": "Off", "Chain": "Ingles", "Channel": "Supermarket", "Cases": 0.50},
    {"Account": "Ingles #061", "City": "Cornelia", "State": "GA", "Premise": "Off", "Chain": "Ingles", "Channel": "Supermarket", "Cases": 0.42},
    {"Account": "Ingles #419", "City": "Commerce", "State": "GA", "Premise": "Off", "Chain": "Ingles", "Channel": "Supermarket", "Cases": 0.42},
    {"Account": "Ingles #451_", "City": "Auburn", "State": "GA", "Premise": "Off", "Chain": "Ingles", "Channel": "Supermarket", "Cases": 0.42},
])

# NEW first-timers below 1/3 case (scrubbed per new methodology, Oct 2026 onward)
new_pods_watchlist = pd.DataFrame([
    {"Account": "Food Lion #0391", "City": "Virginia Beach", "State": "VA", "Premise": "Off", "Chain": "Food Lion", "Channel": "Supermarket", "Cases": 0.25},
    {"Account": "Food Lion #0517", "City": "Yorktown", "State": "VA", "Premise": "Off", "Chain": "Food Lion", "Channel": "Supermarket", "Cases": 0.25},
    {"Account": "Micucci S Grocery Company", "City": "Portland", "State": "ME", "Premise": "Off", "Chain": "(indep)", "Channel": "Supermarket", "Cases": 0.25},
    {"Account": "Phoenix Wine Storage", "City": "Phoenix", "State": "AZ", "Premise": "On", "Chain": "(indep)", "Channel": "Bar/Tavern", "Cases": 0.17},
    {"Account": "Angelina S Italian Cuisine", "City": "Lake Havasu City", "State": "AZ", "Premise": "On", "Chain": "(indep)", "Channel": "Restaurant", "Cases": 0.08},
    {"Account": "Autumn Kozer", "City": "Apex", "State": "NC", "Premise": "Off", "Chain": "(indep)", "Channel": "Non-Retail", "Cases": 0.08},
    {"Account": "Mcqueen Champagne Bar", "City": "Woodinville", "State": "WA", "Premise": "On", "Chain": "(indep)", "Channel": "Bar/Tavern", "Cases": 0.08},
    {"Account": "Morels Deck Food", "City": "New Roads", "State": "LA", "Premise": "On", "Chain": "(indep)", "Channel": "Restaurant", "Cases": 0.08},
    {"Account": "Sachet", "City": "Dallas", "State": "TX", "Premise": "On", "Chain": "(indep)", "Channel": "Restaurant", "Cases": 0.08},
    {"Account": "Scisciano Italia", "City": "San Antonio", "State": "TX", "Premise": "On", "Chain": "(indep)", "Channel": "Restaurant", "Cases": 0.08},
    {"Account": "Dthein", "City": "Chicago", "State": "IL", "Premise": "On", "Chain": "(indep)", "Channel": "Golf/ Country Club", "Cases": 0},
    {"Account": "Market Square of Woodward", "City": "Birmingham", "State": "MI", "Premise": "Off", "Chain": "Market Square Supermarkets", "Channel": "Other Off Premise", "Cases": 0},
])
new_pods_week = new_pods_week.sort_values(["Premise", "Cases"], ascending=[True, False]).reset_index(drop=True)

# POD ORDER RECENCY — built by build_pod_recency.py from weekly Ethica snapshots
# Status: Green = last order ≤60d ago · Yellow = 60–90d · Red = 90+d (or pre-snapshot-history)
import json
import os
_recency_path = os.path.join(os.path.dirname(__file__), "pod_recency.json")
with open(_recency_path, "r", encoding="utf-8") as _f:
    _recency = json.load(_f)
pod_recency_df = pd.DataFrame(_recency["pods"])
POD_RECENCY_AS_OF = _recency["as_of"]
POD_RECENCY_EARLIEST_SNAPSHOT = _recency["earliest_snapshot"]

# Compute POD active/warming/stale summary counts here (used by Overview goal
# tracker + rebuilt POD Recency tab). Chain / trade-channel joins that need
# on_trade_channels / off_trade_channels happen later, after those frames are
# built.
_POD_TOTAL          = len(pod_recency_df)
_POD_ACTIVE         = int((pod_recency_df["status"] == "Green").sum())
_POD_WARMING        = int((pod_recency_df["status"] == "Yellow").sum())
_POD_STALE          = int((pod_recency_df["status"] == "Red").sum())
_POD_ACTIVE_PCT     = (_POD_ACTIVE  / _POD_TOTAL * 100) if _POD_TOTAL else 0
_POD_INACTIVE_PCT   = 100 - _POD_ACTIVE_PCT
_POD_STATE_COUNT    = int(pod_recency_df["state"].nunique())
_POD_YTD_CASES      = float(pod_recency_df["ytd_cases"].sum())

# IRI weekly retail-scan data (Ethica-provided IRI panel)
_iri_path = os.path.join(os.path.dirname(__file__), "iri.json")
with open(_iri_path, "r", encoding="utf-8") as _f:
    _iri = json.load(_f)
iri_df = pd.DataFrame(_iri["weeks"])
iri_df["week_ending"] = pd.to_datetime(iri_df["week_ending"])
IRI_AS_OF = _iri["as_of"]

# Sample tracking (Lucci vs Ethica-funded sample activity)
with open(os.path.join(os.path.dirname(__file__), "samples.json"), "r", encoding="utf-8") as _f:
    _samples = json.load(_f)
samples_by_bucket_df = pd.DataFrame(_samples["by_bucket"])
samples_by_funded_df = pd.DataFrame(_samples["by_funded_by"])
samples_top_accts_df = pd.DataFrame(_samples["top_accounts"])
SAMPLES_NOTE = _samples["notes"]
SAMPLES_AS_OF = _samples.get("as_of", "")

# New PODs velocity (weekly count + this-week breakdown by state/channel)
with open(os.path.join(os.path.dirname(__file__), "new_pods_velocity.json"), "r", encoding="utf-8") as _f:
    _velocity = json.load(_f)
velocity_df = pd.DataFrame(_velocity["weekly"])
velocity_df["week_ending"] = pd.to_datetime(velocity_df["week_ending"])
new_pods_by_state_df = pd.DataFrame(_velocity["this_week_by_state"])
new_pods_by_channel_on_df = pd.DataFrame(_velocity["this_week_by_channel_on"])
new_pods_by_channel_off_df = pd.DataFrame(_velocity["this_week_by_channel_off"])

# Circana retail-scan data (chain-level, delivered weekly ~2-3 weeks behind)
_circana_path = os.path.join(os.path.dirname(__file__), "circana.json")
if os.path.exists(_circana_path):
    with open(_circana_path, "r", encoding="utf-8") as _f:
        _circana = json.load(_f)
    circana_chains_df = pd.DataFrame(_circana.get("chains", []))
    CIRCANA_AS_OF = _circana.get("as_of")
    CIRCANA_HEADLINE_GEO = _circana.get("headline_geo", "Total US Final Final")
    CIRCANA_HEADLINE = _circana.get("headline", {})
    CIRCANA_HISTORY = _circana.get("history", [])
    CIRCANA_NOTES = _circana.get("notes", {})
    CIRCANA_LOADED = True
else:
    circana_chains_df = pd.DataFrame()
    CIRCANA_AS_OF = None
    CIRCANA_HEADLINE_GEO = None
    CIRCANA_HEADLINE = {}
    CIRCANA_HISTORY = []
    CIRCANA_NOTES = {}
    CIRCANA_LOADED = False

# State-level WEEKLY ACTUALS (kept for reference but no longer used in main UI)
# State Performance now uses same-period comparison: Apr 1-24 vs Mar 1-27 from on_states/off_states.
state_weekly = pd.DataFrame([
    # ON-PREMISE
    {"Premise": "ON", "State": "AZ", "L7d Cases": 3.00, "P7d Cases": 3.00, "L7d PODs": 2, "P7d PODs": 1},
    {"Premise": "ON", "State": "CA", "L7d Cases": 3.09, "P7d Cases": 14.42, "L7d PODs": 3, "P7d PODs": 8},
    {"Premise": "ON", "State": "CO", "L7d Cases": 0, "P7d Cases": 1.00, "L7d PODs": 0, "P7d PODs": 1},
    {"Premise": "ON", "State": "CT", "L7d Cases": 0, "P7d Cases": 1.00, "L7d PODs": 0, "P7d PODs": 1},
    {"Premise": "ON", "State": "DC", "L7d Cases": 0, "P7d Cases": 0, "L7d PODs": 0, "P7d PODs": 0},
    {"Premise": "ON", "State": "DE", "L7d Cases": 0, "P7d Cases": 0.08, "L7d PODs": 0, "P7d PODs": 1},
    {"Premise": "ON", "State": "FL", "L7d Cases": 0, "P7d Cases": 16.08, "L7d PODs": 0, "P7d PODs": 4},
    {"Premise": "ON", "State": "GA", "L7d Cases": 0, "P7d Cases": 0, "L7d PODs": 0, "P7d PODs": 0},
    {"Premise": "ON", "State": "IL", "L7d Cases": 0, "P7d Cases": 0.08, "L7d PODs": 0, "P7d PODs": 1},
    {"Premise": "ON", "State": "KY", "L7d Cases": 3.50, "P7d Cases": 0, "L7d PODs": 6, "P7d PODs": 0},
    {"Premise": "ON", "State": "MD", "L7d Cases": 5.25, "P7d Cases": 0.08, "L7d PODs": 4, "P7d PODs": 0},
    {"Premise": "ON", "State": "NC", "L7d Cases": 0.33, "P7d Cases": 1.50, "L7d PODs": 1, "P7d PODs": 1},
    {"Premise": "ON", "State": "NJ", "L7d Cases": 1.42, "P7d Cases": 1.33, "L7d PODs": 2, "P7d PODs": 2},
    {"Premise": "ON", "State": "NM", "L7d Cases": 0.17, "P7d Cases": 0, "L7d PODs": 1, "P7d PODs": 0},
    {"Premise": "ON", "State": "NV", "L7d Cases": 0, "P7d Cases": 0, "L7d PODs": 0, "P7d PODs": 0},
    {"Premise": "ON", "State": "NY", "L7d Cases": 7.50, "P7d Cases": 1.17, "L7d PODs": 3, "P7d PODs": 2},
    {"Premise": "ON", "State": "OH", "L7d Cases": 1.09, "P7d Cases": 0.33, "L7d PODs": 2, "P7d PODs": 2},
    {"Premise": "ON", "State": "SC", "L7d Cases": 0.50, "P7d Cases": 0, "L7d PODs": 1, "P7d PODs": 0},
    {"Premise": "ON", "State": "TX", "L7d Cases": 1.66, "P7d Cases": 12.58, "L7d PODs": 2, "P7d PODs": 6},
    {"Premise": "ON", "State": "VA", "L7d Cases": 0, "P7d Cases": 0, "L7d PODs": 0, "P7d PODs": 0},
    {"Premise": "ON", "State": "WA", "L7d Cases": 0.16, "P7d Cases": 0.08, "L7d PODs": 2, "P7d PODs": 1},
    # OFF-PREMISE
    {"Premise": "OFF", "State": "AZ", "L7d Cases": 0, "P7d Cases": 0, "L7d PODs": 0, "P7d PODs": 0},
    {"Premise": "OFF", "State": "CA", "L7d Cases": 17.42, "P7d Cases": 13.08, "L7d PODs": 13, "P7d PODs": 11},
    {"Premise": "OFF", "State": "CO", "L7d Cases": 0, "P7d Cases": 0, "L7d PODs": 0, "P7d PODs": 0},
    {"Premise": "OFF", "State": "CT", "L7d Cases": 3.17, "P7d Cases": 2.00, "L7d PODs": 3, "P7d PODs": 2},
    {"Premise": "OFF", "State": "DC", "L7d Cases": 2.00, "P7d Cases": 1.00, "L7d PODs": 1, "P7d PODs": 1},
    {"Premise": "OFF", "State": "DE", "L7d Cases": 0, "P7d Cases": 0, "L7d PODs": 0, "P7d PODs": 0},
    {"Premise": "OFF", "State": "FL", "L7d Cases": -12.66, "P7d Cases": 6.42, "L7d PODs": 1, "P7d PODs": 8},
    {"Premise": "OFF", "State": "GA", "L7d Cases": 1.00, "P7d Cases": 0, "L7d PODs": 1, "P7d PODs": 0},
    {"Premise": "OFF", "State": "IL", "L7d Cases": 3.00, "P7d Cases": 6.00, "L7d PODs": 3, "P7d PODs": 4},
    {"Premise": "OFF", "State": "KY", "L7d Cases": 0, "P7d Cases": 0, "L7d PODs": 0, "P7d PODs": 0},
    {"Premise": "OFF", "State": "MD", "L7d Cases": 2.00, "P7d Cases": 1.08, "L7d PODs": 2, "P7d PODs": 2},
    {"Premise": "OFF", "State": "NC", "L7d Cases": 1.08, "P7d Cases": 2.42, "L7d PODs": 5, "P7d PODs": 8},
    {"Premise": "OFF", "State": "NJ", "L7d Cases": 4.25, "P7d Cases": 1.17, "L7d PODs": 1, "P7d PODs": 1},
    {"Premise": "OFF", "State": "NM", "L7d Cases": 0, "P7d Cases": 0.17, "L7d PODs": 0, "P7d PODs": 2},
    {"Premise": "OFF", "State": "NY", "L7d Cases": 6.00, "P7d Cases": 4.50, "L7d PODs": 2, "P7d PODs": 4},
    {"Premise": "OFF", "State": "OH", "L7d Cases": 1.00, "P7d Cases": 1.17, "L7d PODs": 0, "P7d PODs": 2},
    {"Premise": "OFF", "State": "SC", "L7d Cases": 1.50, "P7d Cases": 0.50, "L7d PODs": 2, "P7d PODs": 2},
    {"Premise": "OFF", "State": "TX", "L7d Cases": 1.00, "P7d Cases": 6.17, "L7d PODs": 0, "P7d PODs": 7},
    {"Premise": "OFF", "State": "VA", "L7d Cases": 3.34, "P7d Cases": 0.08, "L7d PODs": 4, "P7d PODs": 1},
])

# Trade channel breakdown (Ethica 07.24.26, samples / internal accounts removed)
off_trade_channels = pd.DataFrame([
    {"Trade Channel": "Liquor / Package Store", "YTD Cases": 2042.83, "Dec": 3.42, "Jan": 132.75, "Feb": 192.83, "Mar": 226.00, "Apr": 118.50, "May": 184.25, "Jun": 270.58, "Jul": 312.33, "Aug": 179.17, "Sep": 233.75, "Oct": 189.25},
    {"Trade Channel": "Supermarket", "YTD Cases": 976.08, "Dec": 0, "Jan": 51.50, "Feb": 87.50, "Mar": 124.25, "Apr": 71.58, "May": 155.50, "Jun": 103.92, "Jul": 85.33, "Aug": 92.17, "Sep": 118.75, "Oct": 85.58},
    {"Trade Channel": "Other Off Premise", "YTD Cases": 694.42, "Dec": 5.75, "Jan": 26.33, "Feb": 185.92, "Mar": 42.67, "Apr": 62.08, "May": 47.50, "Jun": 60.83, "Jul": 84.50, "Aug": 54.08, "Sep": 73.50, "Oct": 50.25},
    {"Trade Channel": "General Merchandise", "YTD Cases": 201.00, "Dec": 0, "Jan": 13.00, "Feb": 19.00, "Mar": 4.00, "Apr": 13.00, "May": 8.00, "Jun": 15.00, "Jul": 20.00, "Aug": 15.00, "Sep": 47.00, "Oct": 47.00},
    {"Trade Channel": "Wholesale Club", "YTD Cases": 44.25, "Dec": 0, "Jan": 0, "Feb": 4.00, "Mar": 8.00, "Apr": 3.17, "May": 8.08, "Jun": 6.00, "Jul": 3.00, "Aug": 8.00, "Sep": 3.00, "Oct": 1.00},
    {"Trade Channel": "Convenience / Gas", "YTD Cases": 21.17, "Dec": 1.00, "Jan": 0, "Feb": 1.25, "Mar": 3.83, "Apr": 2.58, "May": 1.25, "Jun": 2.00, "Jul": 2.17, "Aug": 0, "Sep": 4.08, "Oct": 3.00},
    {"Trade Channel": "Fine Wine Store", "YTD Cases": 20.08, "Dec": 0, "Jan": 0, "Feb": 1.08, "Mar": 2.25, "Apr": 2.00, "May": 4.67, "Jun": 2.08, "Jul": 0.92, "Aug": 2.33, "Sep": 3.42, "Oct": 1.33},
    {"Trade Channel": "Small Grocery Store", "YTD Cases": 10.00, "Dec": 0, "Jan": 0, "Feb": 0, "Mar": 0, "Apr": 6.00, "May": 1.00, "Jun": 2.00, "Jul": 0, "Aug": 0, "Sep": 1.00, "Oct": 0},
    {"Trade Channel": "Retail Specialty Services", "YTD Cases": 1.75, "Dec": 0, "Jan": 0, "Feb": 0.50, "Mar": 0, "Apr": 0, "May": 0.25, "Jun": 0, "Jul": 0, "Aug": 1.00, "Sep": 0, "Oct": 0},
])

on_trade_channels = pd.DataFrame([
    {"Trade Channel": "Restaurant", "YTD Cases": 1210.17, "Dec": 14.25, "Jan": 17.83, "Feb": 84.17, "Mar": 123.17, "Apr": 150.17, "May": 158.58, "Jun": 127.17, "Jul": 164.33, "Aug": 96.50, "Sep": 133.58, "Oct": 140.42},
    {"Trade Channel": "Bar / Tavern", "YTD Cases": 243.17, "Dec": 0.08, "Jan": 5.08, "Feb": 10.33, "Mar": 16.17, "Apr": 25.50, "May": 24.33, "Jun": 42.17, "Jul": 22.42, "Aug": 21.67, "Sep": 51.75, "Oct": 23.67},
    {"Trade Channel": "Other On Premise", "YTD Cases": 167.83, "Dec": 1.00, "Jan": 2.00, "Feb": 19.08, "Mar": 10.42, "Apr": 11.33, "May": 25.50, "Jun": 20.50, "Jul": 28.50, "Aug": 17.00, "Sep": 14.17, "Oct": 18.33},
    {"Trade Channel": "Hotel / Motel", "YTD Cases": 147.00, "Dec": 0, "Jan": 0.42, "Feb": 4.50, "Mar": 3.58, "Apr": 10.33, "May": 14.08, "Jun": 49.83, "Jul": 8.67, "Aug": 19.00, "Sep": 24.33, "Oct": 12.25},
    {"Trade Channel": "Golf / Country Club", "YTD Cases": 76.00, "Dec": 1.00, "Jan": 3.00, "Feb": 2.00, "Mar": 10.58, "Apr": 5.25, "May": 30.67, "Jun": 7.25, "Jul": 3.50, "Aug": 8.67, "Sep": 4.00, "Oct": 0.08},
    {"Trade Channel": "Concessionaire", "YTD Cases": 14.50, "Dec": 0, "Jan": 0, "Feb": 0.25, "Mar": 0, "Apr": 0.25, "May": 3.00, "Jun": 0, "Jul": 3.00, "Aug": 5.00, "Sep": 2.00, "Oct": 1.00},
    {"Trade Channel": "Special Event / Temp License", "YTD Cases": 5.50, "Dec": 0, "Jan": 0, "Feb": 0, "Mar": 0, "Apr": 2.00, "May": 1.00, "Jun": 0.50, "Jul": 1.00, "Aug": 0, "Sep": 1.00, "Oct": 0},
    {"Trade Channel": "Fine Dining / White Tablecloth", "YTD Cases": 0.25, "Dec": 0, "Jan": 0, "Feb": 0, "Mar": 0.25, "Apr": 0, "May": 0, "Jun": 0, "Jul": 0, "Aug": 0, "Sep": 0, "Oct": 0},
    {"Trade Channel": "Recreation / Entertainment", "YTD Cases": 0.17, "Dec": 0, "Jan": 0, "Feb": 0, "Mar": 0.08, "Apr": 0, "May": 0, "Jun": 0.08, "Jul": 0, "Aug": 0, "Sep": 0, "Oct": 0},
])

# ─── Re-derive top-account / trade-channel monthly rollups from pod_recency ────
# The hardcoded top_accounts / on_trade_channels / off_trade_channels frames
# above only carry Jan→Oct columns. pod_recency_df carries every month through
# Dec MTD, so we join Nov26 / Dec26 columns onto the existing frames (and extend
# the trade-channel frames) rather than rebuilding chain/channel lookups from
# scratch (which would lose the manual "States" column on top_accounts).
def _norm_name(s):
    return str(s).strip().upper().replace(" & ", " AND ").replace("&", "AND")

_pr_df = pod_recency_df.copy()
_pr_df["_chain_key"] = _pr_df["chain"].fillna("").map(_norm_name)
_pr_df["_acct_key"]  = _pr_df["account"].fillna("").map(_norm_name)

# Chain-level monthly cases (sum across all accounts for that chain).
_chain_nov_dec = _pr_df.groupby("_chain_key", as_index=False)[["nov26", "dec26"]].sum()
_chain_nov_dec.columns = ["_chain_key", "Nov26 Cases", "Dec26 Cases"]

_top_acct_key = top_accounts["Account"].map(_norm_name)
_top_acct_merge = pd.DataFrame({"_chain_key": _top_acct_key}).merge(
    _chain_nov_dec, on="_chain_key", how="left"
).fillna(0)
top_accounts["Nov Cases"] = _top_acct_merge["Nov26 Cases"].values
top_accounts["Dec Cases"] = _top_acct_merge["Dec26 Cases"].values

# state_top_accounts enrichment: lookup by chain+state (same chain may span states).
_pr_chain_state = _pr_df.groupby(["_chain_key", "state"], as_index=False)[["nov26", "dec26"]].sum()
_pr_chain_state.columns = ["_chain_key", "State", "Nov Cases", "Dec Cases"]
_sta_key = state_top_accounts["Account"].map(_norm_name)
_sta_merge = pd.DataFrame({"_chain_key": _sta_key, "State": state_top_accounts["State"].values}).merge(
    _pr_chain_state, on=["_chain_key", "State"], how="left"
).fillna(0)
state_top_accounts["Nov Cases"] = _sta_merge["Nov Cases"].values
state_top_accounts["Dec Cases"] = _sta_merge["Dec Cases"].values

# Account-level lookup for top_restaurants_bars (uses Restaurant + State + City).
_pr_acct_cs = _pr_df.groupby(["_acct_key", "state", "city"], as_index=False)[["nov26", "dec26"]].sum()
_pr_acct_cs.columns = ["_acct_key", "State", "City", "Nov", "Dec"]
_pr_acct_cs["City"] = _pr_acct_cs["City"].map(lambda c: str(c).upper())
_rb_key = top_restaurants_bars["Restaurant"].map(_norm_name)
_rb_merge = pd.DataFrame({
    "_acct_key": _rb_key,
    "State":     top_restaurants_bars["State"].values,
    "City":      top_restaurants_bars["City"].map(lambda c: str(c).upper()).values,
}).merge(_pr_acct_cs, on=["_acct_key", "State", "City"], how="left").fillna(0)
top_restaurants_bars["Nov"] = _rb_merge["Nov"].values
top_restaurants_bars["Dec"] = _rb_merge["Dec"].values

# Trade channel rollups — derive Nov26 / Dec26 from pod_recency_df.
def _normalize_channel(s):
    out = str(s).strip().upper().replace("/", " ")
    return " ".join(out.split())  # collapse any run of whitespace to single space

_pr_df["_chan_key"] = _pr_df["channel"].fillna("").map(_normalize_channel)
_pr_chan_month = _pr_df.groupby(["premise", "_chan_key"], as_index=False)[["nov26", "dec26"]].sum()

def _add_nov_dec_to_trade(trade_df, premise_token):
    _sub = _pr_chan_month[_pr_chan_month["premise"].astype(str).str.upper() == premise_token]
    _sub = _sub.rename(columns={"_chan_key": "_key", "nov26": "Nov", "dec26": "Dec"})
    _keys = trade_df["Trade Channel"].map(_normalize_channel)
    _merge = pd.DataFrame({"_key": _keys}).merge(_sub[["_key", "Nov", "Dec"]], on="_key", how="left").fillna(0)
    trade_df["Nov"] = _merge["Nov"].values
    trade_df["Dec"] = _merge["Dec"].values
    return trade_df

off_trade_channels = _add_nov_dec_to_trade(off_trade_channels, "OFF")
on_trade_channels  = _add_nov_dec_to_trade(on_trade_channels,  "ON")

top_accounts["Chg vs LM"] = top_accounts["Oct Cases"] - top_accounts["Sep Cases"]
top_accounts["% Growth"] = top_accounts.apply(
    lambda r: ((r["Oct Cases"] - r["Sep Cases"]) / r["Sep Cases"] * 100) if r["Sep Cases"] > 0 else (float("inf") if r["Oct Cases"] > 0 else 0),
    axis=1,
)


# ══════════════════════════════════════════════════════════════════════════════
# NAVIGATION
# ══════════════════════════════════════════════════════════════════════════════
active_tab = st.radio(
    "Dashboard",
    ["Overview", "Shipments", "Depletions", "POD Recency", "Sample Tracking", "Account Explorer", "Circana"],
    horizontal=True,
    label_visibility="collapsed",
)

st.markdown("---")


# ══════════════════════════════════════════════════════════════════════════════
# SHARED MONTH OPTIONS
# ══════════════════════════════════════════════════════════════════════════════
DEPL_MONTHS = ["Nov", "Dec", "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov26", "Dec26"]
SHIP_MONTHS = ["Dec '25", "Jan '26", "Feb '26", "Mar '26", "Apr '26", "May '26", "Jun '26", "Jul '26", "Aug '26", "Sep '26", "Oct '26", "Nov '26"]
ALL_STATES = sorted(set(on_states["State"].tolist() + off_states["State"].tolist()))

# ══════════════════════════════════════════════════════════════════════════════
# OVERVIEW — master cross-channel summary
# ══════════════════════════════════════════════════════════════════════════════
if active_tab == "Overview":
    ov_months = st.multiselect("Filter by Month", DEPL_MONTHS, default=DEPL_MONTHS, key="ov_months")
    gm_filt = grand_monthly[grand_monthly["Month"].isin(ov_months)]
    cm_filt = combined_monthly[combined_monthly["Month"].isin(ov_months)]

    total_cases = gm_filt["Cases"].sum()
    total_on = cm_filt["On-Premise"].sum()
    total_off = cm_filt["Off-Premise"].sum()

    # ── Top KPI strip ───────────────────────────────────────────────────────
    _avg_cs_per_pod = total_cases / _POD_TOTAL if _POD_TOTAL else 0
    c1, c2, c3, c4, c5 = st.columns(5)
    with c1:
        st.markdown(kpi("Total Depletions YTD", f"{total_cases:,.2f}", f"Cases · samples excl · as of {DEPLETION_AS_OF}", dark=True), unsafe_allow_html=True)
    with c2:
        st.markdown(kpi("Total YTD PODs", f"{_POD_TOTAL:,}", f"{_POD_STATE_COUNT} active states", dark=True), unsafe_allow_html=True)
    with c3:
        st.markdown(kpi("Avg Cases / POD YTD", f"{_avg_cs_per_pod:.2f}",
                         f"{total_cases:,.0f} cs ÷ {_POD_TOTAL:,} PODs · blended across cohorts"), unsafe_allow_html=True)
    with c4:
        st.markdown(kpi("Cases Shipped", "9,916", "Dec '25 – Nov '26 · 12 months"), unsafe_allow_html=True)
    with c5:
        _rv  = REORDER_METRICS["reorder_volume_pct"]
        _rc  = REORDER_METRICS["reorder_cases"]
        st.markdown(kpi("Reorder Volume", f"{_rv:.1f}%", f"{_rc:,.0f} cases from repeat orders"), unsafe_allow_html=True)

    # ── Goal Tracker — benchmark-anchored KPIs ──────────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    section_title("2026 Goal Tracker — Actual vs Plan")
    st.caption(
        "Benchmarks pulled from the Path-to-25,000-Cases plan. "
        "Reorder rates use a 60-day lookback on PODs that have had time to come back. "
        "New PODs/wk shows this week + 4-wk trailing avg against the ~48/wk 2026 goal."
    )
    _rr      = REORDER_METRICS["reorder_rate_pct"]
    _rr_on   = REORDER_METRICS["reorder_rate_on_pct"]
    _rr_off  = REORDER_METRICS["reorder_rate_off_pct"]
    _velo_df = velocity_df.dropna(subset=["new_pods"])
    _wk_actual = int(_velo_df["new_pods"].iloc[-1]) if len(_velo_df) else 0
    _wk_avg4   = _velo_df.tail(4)["new_pods"].mean() if len(_velo_df) >= 4 else (_velo_df["new_pods"].mean() if len(_velo_df) else 0)

    g1, g2, g3, g4 = st.columns(4)
    with g1:
        st.markdown(kpi_goal(
            "Reorder Rate — Overall", _rr, BENCHMARKS_2026["reorder_rate_overall_pct"],
            sub_prefix=f"{REORDER_METRICS['reorder_count']:,} / {REORDER_METRICS['eligible_pods']:,} eligible PODs"
        ), unsafe_allow_html=True)
    with g2:
        st.markdown(kpi_goal(
            "Reorder Rate — On-Prem", _rr_on, BENCHMARKS_2026["reorder_rate_on_pct"],
            sub_prefix="60-day lookback on on-prem accounts"
        ), unsafe_allow_html=True)
    with g3:
        st.markdown(kpi_goal(
            "Reorder Rate — Off-Prem", _rr_off, BENCHMARKS_2026["reorder_rate_off_pct"],
            sub_prefix="60-day lookback on off-prem accounts"
        ), unsafe_allow_html=True)
    with g4:
        st.markdown(kpi_goal(
            "New PODs This Week", float(_wk_actual), float(BENCHMARKS_2026["new_pods_per_week"]),
            unit="", fmt="{:.0f}", close_threshold=5,
            sub_prefix=f"4-wk avg: {_wk_avg4:.1f}/wk · goal ~48/wk"
        ), unsafe_allow_html=True)

    # ── Channel mix vs 36/64 target ─────────────────────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    section_title("Channel Mix — Actual vs 36/64 Target")
    _on_pct  = (total_on  / total_cases * 100) if total_cases else 0
    _off_pct = (total_off / total_cases * 100) if total_cases else 0
    _on_tgt  = BENCHMARKS_2026["channel_on_target_pct"]
    _off_tgt = BENCHMARKS_2026["channel_off_target_pct"]
    _on_gap  = _on_pct - _on_tgt     # +ve = ahead of target
    _off_gap = _off_pct - _off_tgt   # +ve = still over-indexed on off-prem
    st.caption(
        f"The 25k plan assumes a {_on_tgt:.0f}% / {_off_tgt:.0f}% On-Prem / Off-Prem split. "
        f"YTD mix is {_on_pct:.1f}% / {_off_pct:.1f}%. "
        f"{'On-prem is ahead of target.' if _on_gap >= 0 else f'On-prem is {-_on_gap:.1f} pts short of target.'}"
    )
    # Per-premise POD counts — use pod_recency as source of truth.
    _on_pods  = int((pod_recency_df["premise"].astype(str).str.upper() == "ON").sum())
    _off_pods = int((pod_recency_df["premise"].astype(str).str.upper() == "OFF").sum())
    _on_cs_per_pod  = total_on  / _on_pods  if _on_pods  else 0
    _off_cs_per_pod = total_off / _off_pods if _off_pods else 0
    cm1, cm2 = st.columns(2)
    with cm1:
        st.markdown(kpi_goal(
            "On-Premise Share", _on_pct, _on_tgt,
            higher_is_better=True, close_threshold=3,
            sub_prefix=f"{total_on:,.1f} of {total_cases:,.1f} cs YTD · {_on_pods:,} on-prem PODs · {_on_cs_per_pod:.2f} cs/POD"
        ), unsafe_allow_html=True)
    with cm2:
        st.markdown(kpi_goal(
            "Off-Premise Share", _off_pct, _off_tgt,
            higher_is_better=False, close_threshold=3,
            sub_prefix=f"{total_off:,.1f} of {total_cases:,.1f} cs YTD · {_off_pods:,} off-prem PODs · {_off_cs_per_pod:.2f} cs/POD"
        ), unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2 = st.columns(2)

    with col1:
        section_title("Monthly Depletions (Cases)")
        st.plotly_chart(bar_chart(gm_filt, "Month", "Cases"), use_container_width=True)

    with col2:
        section_title("On-Premise vs Off-Premise by Month")
        st.plotly_chart(
            grouped_bar(cm_filt, "Month", "On-Premise", "Off-Premise", "On-Premise", "Off-Premise"),
            use_container_width=True,
        )

    # ── BUSINESS HEALTH ──────────────────────────────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    section_title("Business Health — Existing vs New PODs")
    _pm = REORDER_METRICS["partial_month_split"]
    _coh = REORDER_METRICS["cohort_velocity"]
    # Running "existing" POD base = all cohorts BEFORE the partial month
    _existing_pods = sum(c["pods"] for c in _coh if c["first_month"] != _pm["month"])
    _existing_vel  = sum(c["pods"] * c["avg_monthly_velocity"] for c in _coh if c["first_month"] != _pm["month"]) / max(_existing_pods, 1)

    bh1, bh2, bh3 = st.columns(3)
    with bh1:
        st.markdown(kpi(f"{_pm['month']} Cases from Existing PODs",
                        f"{_pm['cases_from_existing_pods']:,.1f}",
                        f"{_pm['pct_from_existing']:.0f}% of {_pm['month']} · base of {_existing_pods:,} accounts",
                        dark=True), unsafe_allow_html=True)
    with bh2:
        st.markdown(kpi(f"{_pm['month']} Cases from New PODs",
                        f"{_pm['cases_from_new_pods']:,.1f}",
                        f"{_pm['pct_from_new']:.0f}% of {_pm['month']} · first-timers only"), unsafe_allow_html=True)
    with bh3:
        _new_pods = next((c["pods"] for c in _coh if c["first_month"]==_pm["month"]), 0)
        _new_vel  = next((c["avg_monthly_velocity"] for c in _coh if c["first_month"]==_pm["month"]), 0)
        st.markdown(kpi("Avg monthly velocity",
                         f"{_existing_vel:.2f} / {_new_vel:.2f}",
                         f"Existing vs new c/POD/month"), unsafe_allow_html=True)

    # Cohort velocity table — avg cases/POD/month by first-order month
    st.caption(
        f"**Reading the cohort table:** each row is the group of accounts that FIRST depleted Lucci in that month. "
        f"'Avg monthly velocity' = YTD cases ÷ months tracked, telling you how productive each cohort has been on average. "
        f"Earlier cohorts have had more time to accumulate but should also show a steadier run-rate. "
        f"Of {_pm['month']} 2026 depletions, **{_pm['pct_from_existing']:.0f}%** came from existing accounts and **{_pm['pct_from_new']:.0f}%** from brand-new placements — "
        f"a healthy sign that new wins aren't masking soft performance in the base."
    )
    coh_df = pd.DataFrame(_coh).rename(columns={
        "first_month":"First Month","pods":"PODs",
        "avg_ytd_cases":"Avg YTD Cases/POD",
        "months_tracked":"Months Tracked",
        "avg_monthly_velocity":"Avg Monthly Velocity (c/POD)",
    })
    st.dataframe(
        coh_df, use_container_width=True, hide_index=True, height=380,
        column_config={
            "PODs": st.column_config.NumberColumn("PODs", format="%d"),
            "Avg YTD Cases/POD": st.column_config.NumberColumn("Avg YTD Cases/POD", format="%.2f"),
            "Months Tracked": st.column_config.NumberColumn("Months Tracked", format="%d"),
            "Avg Monthly Velocity (c/POD)": st.column_config.NumberColumn("Monthly Velocity (c/POD)", format="%.2f"),
        },
    )

    # Monthly detail — click column headers to sort
    st.markdown("<br>", unsafe_allow_html=True)
    section_title("Monthly Detail")
    st.caption("Oct & Nov final · Dec MTD through 12/11/2026 (35% of month). Click any column to sort.")
    cd_filt = channel_detail[channel_detail["Short"].isin(ov_months)].copy()
    cd_display = cd_filt[["Month", "Total Depletions", "Compare Ref", "Depl Change vs LM", "% Change vs LM", "On-Premise", "Off-Premise"]].copy()
    st.dataframe(
        cd_display, use_container_width=True, hide_index=True, height=500,
        column_config={
            "Month":               st.column_config.TextColumn("Month"),
            "Total Depletions":    st.column_config.NumberColumn("Total Depletions", format="%.2f"),
            "Compare Ref":         st.column_config.TextColumn("Compared To"),
            "Depl Change vs LM":   st.column_config.NumberColumn("Δ vs prior", format="%+.2f"),
            "% Change vs LM":      st.column_config.NumberColumn("% Change", format="%+.1f%%"),
            "On-Premise":          st.column_config.NumberColumn("On-Premise", format="%.2f"),
            "Off-Premise":         st.column_config.NumberColumn("Off-Premise", format="%.2f"),
        },
    )

    # Top 3 States — sortable
    section_title("Top States by Depletions")
    st.caption("Top-performing states in the filtered period · click any column to sort.")
    top3_display = top3_states[["State", "Total Cases", "Total PODs", "On Cases", "Off Cases"]].copy()
    st.dataframe(
        top3_display, use_container_width=True, hide_index=True, height=180,
        column_config={
            "Total Cases": st.column_config.NumberColumn("Total Cases", format="%.2f"),
            "Total PODs":  st.column_config.NumberColumn("Total PODs", format="%d"),
            "On Cases":    st.column_config.NumberColumn("On-Premise Cases", format="%.2f"),
            "Off Cases":   st.column_config.NumberColumn("Off-Premise Cases", format="%.2f"),
        },
    )

    # ── NEW PODs THIS PAST WEEK ──────────────────────────────────────────────
    section_title("New PODs This Past Week")
    # Combine real new + watchlist for totals so KPI matches week-over-week velocity series
    _all_new = pd.concat([new_pods_week, new_pods_watchlist], ignore_index=True)
    n_total = len(_all_new)
    n_on = int((_all_new["Premise"] == "On").sum())
    n_off = int((_all_new["Premise"] == "Off").sum())
    cs_total = _all_new["Cases"].sum()
    cs_on = _all_new.loc[_all_new["Premise"] == "On", "Cases"].sum()
    cs_off = _all_new.loc[_all_new["Premise"] == "Off", "Cases"].sum()
    state_count = _all_new["State"].nunique()
    # 4-week rolling avg from velocity for context
    velo = velocity_df.dropna(subset=["new_pods"])
    last4 = velo.tail(4)["new_pods"].mean() if len(velo) >= 4 else velo["new_pods"].mean() if len(velo) else 0
    vs_avg = int(round(n_total - last4)) if last4 else 0
    st.caption(
        f"📍 Week of {DEPLETION_AS_OF} · samples excluded · accounts that first depleted Lucci during this week"
    )

    _bench_wk = BENCHMARKS_2026["new_pods_per_week"]
    _bench_delta = n_total - _bench_wk
    _bench_sign = "+" if _bench_delta >= 0 else ""
    npk1, npk2, npk3, npk4 = st.columns(4)
    with npk1:
        st.markdown(kpi("🆕 New PODs This Week", f"{n_total}",
                         f"{'+' if vs_avg >= 0 else ''}{vs_avg} vs 4-wk avg ({last4:.0f}) · "
                         f"{_bench_sign}{_bench_delta} vs ~{_bench_wk}/wk goal", dark=True), unsafe_allow_html=True)
    with npk2:
        st.markdown(kpi("New · On-Premise", f"{n_on}", f"{cs_on:.2f} cases"), unsafe_allow_html=True)
    with npk3:
        st.markdown(kpi("New · Off-Premise", f"{n_off}", f"{cs_off:.2f} cases"), unsafe_allow_html=True)
    with npk4:
        st.markdown(kpi("States with new PODs", f"{state_count}", f"{cs_total:.2f} cases added"), unsafe_allow_html=True)

    # (b) Weekly velocity — last 8 weeks with WoW % change + vs-goal column
    st.markdown("<br>", unsafe_allow_html=True)
    section_title("New PODs · Week-over-Week")
    _bench_wk = BENCHMARKS_2026["new_pods_per_week"]
    _wk_hits = 0
    _wk_total = 0
    velo_recent = velo.tail(8).copy()
    velo_recent["Week Ending"] = velo_recent["week_ending"].dt.strftime("%b %d")
    velo_recent["New PODs"] = velo_recent["new_pods"].astype(int)
    velo_recent["WoW %"] = velo_recent["new_pods"].pct_change() * 100
    velo_recent["vs Goal"] = velo_recent["new_pods"] - _bench_wk
    _wk_hits = int((velo_recent["New PODs"] >= _bench_wk).sum())
    _wk_total = int(len(velo_recent))
    st.caption(
        f"Weekly new-account count with WoW % change and delta vs the 2026 ~{_bench_wk}/wk goal. "
        f"Last {_wk_total} weeks hit the goal **{_wk_hits}/{_wk_total}** times. Watching for deceleration."
    )
    st.dataframe(
        velo_recent[["Week Ending", "New PODs", "WoW %", "vs Goal"]],
        use_container_width=True, hide_index=True, height=310,
        column_config={
            "New PODs": st.column_config.NumberColumn("New PODs", format="%d"),
            "WoW %":    st.column_config.NumberColumn("WoW %",    format="%+.1f%%"),
            "vs Goal":  st.column_config.NumberColumn(f"vs ~{_bench_wk}/wk goal", format="%+d"),
        },
    )

    # (c) This-week breakdown by state and channel
    st.markdown("<br>", unsafe_allow_html=True)
    npbc1, npbc2 = st.columns(2)
    with npbc1:
        section_title("New PODs · By State (this week)")
        if len(new_pods_by_state_df):
            st.dataframe(
                new_pods_by_state_df.rename(columns={"state": "State", "count": "New PODs"}),
                use_container_width=True, hide_index=True, height=340,
            )
        else:
            st.caption("_No new PODs this week._")
    with npbc2:
        section_title("New PODs · By Channel (this week)")
        st.markdown("**On-Premise**")
        if len(new_pods_by_channel_on_df):
            st.dataframe(
                new_pods_by_channel_on_df.rename(columns={"channel": "Channel", "count": "New PODs"}),
                use_container_width=True, hide_index=True, height=150,
            )
        else:
            st.caption("_No new on-premise this week._")
        st.markdown("**Off-Premise**")
        if len(new_pods_by_channel_off_df):
            st.dataframe(
                new_pods_by_channel_off_df.rename(columns={"channel": "Channel", "count": "New PODs"}),
                use_container_width=True, hide_index=True, height=150,
            )
        else:
            st.caption("_No new off-premise this week._")

    # Full list of new PODs this week
    st.markdown("<br>", unsafe_allow_html=True)
    section_title("New PODs This Week — Full List")
    npk_display = new_pods_week[["Account", "City", "State", "Premise", "Chain", "Channel", "Cases"]].copy()
    st.dataframe(
        npk_display, use_container_width=True, hide_index=True, height=380,
        column_config={"Cases": st.column_config.NumberColumn("YTD Cases", format="%.2f")},
    )

    # ── First-timers below the 1/3-case threshold ─────────────────────────
    # New methodology (Oct 2026 onward): accounts first appearing with
    # <1/3 case YTD are flagged as likely one-off placements/tastings and
    # NOT counted as real new PODs. Existing low-volume accounts are
    # grandfathered (they stay in the POD count).
    if 'new_pods_watchlist' in dir() and len(new_pods_watchlist):
        st.markdown("<br>", unsafe_allow_html=True)
        section_title(f"Watchlist · First-timers below 1/3 case ({len(new_pods_watchlist)})")
        st.caption(
            "Accounts that first appeared this week with fewer than 4 bottles YTD. "
            "Included in the new-POD total above but called out separately — these are typically one-off tastings "
            "that haven't converted to repeat retail velocity yet. Watch for the next 1–2 weeks."
        )
        wl_display = new_pods_watchlist[["Account", "City", "State", "Premise", "Chain", "Channel", "Cases"]].copy()
        st.dataframe(
            wl_display, use_container_width=True, hide_index=True, height=260,
            column_config={"Cases": st.column_config.NumberColumn("YTD Cases", format="%.2f")},
        )

    # Highlight banner
    st.markdown(f"""
    <div class="highlight-banner">
        <div>
            <p style="margin:0; font-size:11px; color:rgba(255,255,255,0.6); letter-spacing:0.15em; text-transform:uppercase;">Filtered Period Summary &middot; Depletions as of {DEPLETION_AS_OF}</p>
            <p style="margin:8px 0 0; font-size:18px; color:white; font-weight:900; letter-spacing:0.02em;">Lucci performance across all channels</p>
            <p style="margin:4px 0 0; font-size:13px; color:rgba(255,255,255,0.7);">{total_cases:,.2f} depletion cases (samples excluded) &middot; {total_on:,.2f} on-premise &middot; {total_off:,.2f} off-premise</p>
        </div>
        <div style="display:flex; gap:32px; flex-shrink:0;">
            <div style="text-align:center;">
                <p style="margin:0; font-size:30px; font-weight:900; color:white; line-height:1;">{total_cases:,.1f}</p>
                <p style="margin:4px 0 0; font-size:11px; color:rgba(255,255,255,0.6); letter-spacing:0.1em;">TOTAL CASES</p>
            </div>
            <div style="text-align:center;">
                <p style="margin:0; font-size:30px; font-weight:900; color:white; line-height:1;">{_POD_TOTAL:,}</p>
                <p style="margin:4px 0 0; font-size:11px; color:rgba(255,255,255,0.6); letter-spacing:0.1em;">TOTAL PODS</p>
            </div>
            <div style="text-align:center;">
                <p style="margin:0; font-size:30px; font-weight:900; color:white; line-height:1;">{_POD_STATE_COUNT}</p>
                <p style="margin:4px 0 0; font-size:11px; color:rgba(255,255,255,0.6); letter-spacing:0.1em;">STATES</p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# SHIPMENTS & REVENUE
# ══════════════════════════════════════════════════════════════════════════════
elif active_tab == "Shipments":
    st.caption("📅 Shipment data through Nov 2026 · Source: Lucci Payment Process + Nov 2026 Coms file (2026 YTD = 7,614 cs)")
    sh_months = st.multiselect("Filter by Month", SHIP_MONTHS, default=SHIP_MONTHS, key="sh_months")
    sc_filt = ship_monthly_cases[ship_monthly_cases["Month"].isin(sh_months)].reset_index(drop=True)

    filt_cases = int(sc_filt["Cases"].sum())
    avg_cases = round(filt_cases / max(len(sc_filt), 1))
    biggest_row = sc_filt.loc[sc_filt["Cases"].idxmax()] if len(sc_filt) > 0 else None

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(kpi("Total Cases Shipped", f"{filt_cases:,}", f"Filtered period · {len(sc_filt)} month(s)", dark=True), unsafe_allow_html=True)
    with c2:
        st.markdown(kpi("Avg Cases / Month", f"{avg_cases:,}", "In filtered period"), unsafe_allow_html=True)
    with c3:
        if biggest_row is not None:
            st.markdown(kpi("Biggest Month", str(biggest_row["Month"]), f"{int(biggest_row['Cases']):,} cases shipped"), unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    section_title("Monthly Cases Shipped")
    fig = bar_chart(sc_filt, "Month", "Cases")
    fig.update_traces(text=sc_filt["Cases"].apply(lambda x: f"{x:,.0f}"), textposition="outside")
    fig.update_layout(height=360)
    st.plotly_chart(fig, use_container_width=True)

    section_title("Monthly Shipment Detail")
    st.caption("Click any column to sort.")
    sc_filt["Chg vs LM"] = sc_filt["Cases"].diff()
    st.dataframe(
        sc_filt[["Month", "Cases", "Chg vs LM"]],
        use_container_width=True, hide_index=True, height=280,
        column_config={
            "Cases":     st.column_config.NumberColumn("Cases", format="%d"),
            "Chg vs LM": st.column_config.NumberColumn("Δ vs prior", format="%+d"),
        },
    )


# ══════════════════════════════════════════════════════════════════════════════
# DEPLETIONS — merged On + Off Premise
# ══════════════════════════════════════════════════════════════════════════════
elif active_tab == "Depletions":
    st.caption(f"📅 Depletion data as of **{DEPLETION_AS_OF}** · Samples / internal accounts excluded · Source: Ethica weekly snapshots")
    fc1, fc2 = st.columns(2)
    with fc1:
        dp_months = st.multiselect("Filter by Month", DEPL_MONTHS, default=DEPL_MONTHS, key="dp_months")
    with fc2:
        dp_states = st.multiselect("Filter by State", ALL_STATES, default=ALL_STATES, key="dp_states")

    cm_filt = combined_monthly[combined_monthly["Month"].isin(dp_months)]
    gm_filt = grand_monthly[grand_monthly["Month"].isin(dp_months)]
    on_filt = on_states[on_states["State"].isin(dp_states)]
    off_filt = off_states[off_states["State"].isin(dp_states)]

    total_on = on_filt["YTD Cases"].sum()
    total_off = off_filt["YTD Cases"].sum()
    total_all = total_on + total_off
    total_on_pods = int(on_filt["YTD PODs"].sum())
    total_off_pods = int(off_filt["YTD PODs"].sum())
    total_pods = total_on_pods + total_off_pods
    on_pct = round(total_on / total_all * 100) if total_all > 0 else 0
    off_pct = 100 - on_pct

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(kpi("Total YTD (Cases)", f"{total_all:,.2f}", f"as of {DEPLETION_AS_OF}", dark=True), unsafe_allow_html=True)
    with c2:
        st.markdown(kpi("Total PODs", f"{total_pods:,}", f"as of {DEPLETION_AS_OF}"), unsafe_allow_html=True)
    with c3:
        st.markdown(kpi("On-Premise YTD", f"{total_on:,.2f}", f"{total_on_pods} PODs · {on_pct}% of total"), unsafe_allow_html=True)
    with c4:
        st.markdown(kpi("Off-Premise YTD", f"{total_off:,.2f}", f"{total_off_pods} PODs · {off_pct}% of total"), unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Depletions + Active PODs trend (new line chart) ──
    section_title("Depletions & Active PODs by Month")
    st.caption("Monthly depletions (cases, left axis) alongside monthly active POD count (accounts that ordered that month, right axis).")
    st.plotly_chart(
        dual_axis_line(gm_filt, "Month", "Cases", "PODs",
                        "Depletions (Cases)", "Active PODs"),
        use_container_width=True,
    )

    st.markdown("<br>", unsafe_allow_html=True)

    section_title("On-Premise vs Off-Premise by Month")
    st.plotly_chart(
        grouped_bar(cm_filt, "Month", "On-Premise", "Off-Premise", "On-Premise", "Off-Premise"),
        use_container_width=True,
    )

    # Monthly detail table — same-period MoM for partial months
    section_title("Monthly Depletion Detail")
    st.caption(f"Samples excluded · as of {DEPLETION_AS_OF} · Oct & Nov final · Dec MTD through 12/11/2026 (35% of month). Click any column to sort.")
    cd_filt = channel_detail[channel_detail["Short"].isin(dp_months)].copy()
    cd_display = cd_filt[["Month", "Total Depletions", "Total PODs", "Compare Ref", "Depl Change vs LM", "% Change vs LM", "On-Premise", "Off-Premise"]].copy()
    st.dataframe(
        cd_display, use_container_width=True, hide_index=True, height=530,
        column_config={
            "Month":               st.column_config.TextColumn("Month"),
            "Total Depletions":    st.column_config.NumberColumn("Total Depletions", format="%.2f"),
            "Total PODs":          st.column_config.NumberColumn("Active PODs", format="%d"),
            "Compare Ref":         st.column_config.TextColumn("Compared To"),
            "Depl Change vs LM":   st.column_config.NumberColumn("Δ vs prior", format="%+.2f"),
            "% Change vs LM":      st.column_config.NumberColumn("% Change", format="%+.1f%%"),
            "On-Premise":          st.column_config.NumberColumn("On-Premise", format="%.2f"),
            "Off-Premise":         st.column_config.NumberColumn("Off-Premise", format="%.2f"),
        },
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # ── State Performance — Oct / Nov / Dec with new PODs ──
    section_title("State Performance — Oct / Nov / Dec")
    st.caption(f"As of {DEPLETION_AS_OF}. Oct and Nov final · Dec MTD through 12/11 (35% of month). 'YTD PODs' = unique accounts active YTD. 'New Oct/Nov/Dec PODs' = accounts that first depleted Lucci that month. Samples excluded.")

    state_view = st.radio(
        "View",
        ["Total", "On-Premise", "Off-Premise"],
        horizontal=True,
        key="state_view_toggle",
        label_visibility="collapsed",
    )

    on_f = on_states[on_states["State"].isin(dp_states)].copy()
    off_f = off_states[off_states["State"].isin(dp_states)].copy()

    sp_cols = ["Oct Cases", "Nov Cases", "Dec Cases", "YTD PODs", "New Oct PODs", "New Nov PODs", "New Dec PODs"]
    if state_view == "On-Premise":
        sp = on_f[["State"] + sp_cols].copy()
    elif state_view == "Off-Premise":
        sp = off_f[["State"] + sp_cols].copy()
    else:
        on_agg = on_f.groupby("State", as_index=False)[sp_cols].sum()
        off_agg = off_f.groupby("State", as_index=False)[sp_cols].sum()
        sp = pd.concat([on_agg, off_agg]).groupby("State", as_index=False).sum()

    sp = sp.sort_values("Nov Cases", ascending=False).reset_index(drop=True)

    sp_display = sp[["State", "Oct Cases", "Nov Cases", "Dec Cases", "YTD PODs", "New Oct PODs", "New Nov PODs", "New Dec PODs"]].copy()

    st.caption("Dec MTD through 12/11 (35% of month). Click any column header to sort.")
    st.dataframe(
        sp_display, use_container_width=True, hide_index=True, height=520,
        column_config={
            "Oct Cases":     st.column_config.NumberColumn("Oct Cases", format="%.2f"),
            "Nov Cases":     st.column_config.NumberColumn("Nov Cases", format="%.2f"),
            "Dec Cases":     st.column_config.NumberColumn("Dec MTD",   format="%.2f"),
            "YTD PODs":      st.column_config.NumberColumn("YTD PODs", format="%d"),
            "New Oct PODs":  st.column_config.NumberColumn("New Oct PODs", format="%d"),
            "New Nov PODs":  st.column_config.NumberColumn("New Nov PODs", format="%d"),
            "New Dec PODs":  st.column_config.NumberColumn("New Dec PODs", format="%d"),
        },
    )

    # ── State Drill-Down: Top accounts within key 5 states ──
    st.markdown("<br>", unsafe_allow_html=True)
    section_title("Top Accounts by Key State")
    st.caption(f"Top accounts within the top 6 states by combined depletions · sorted by YTD cases · as of {DEPLETION_AS_OF} · Samples excluded")

    drill_state = st.radio(
        "Drill-down state",
        ["CA", "NY", "NJ", "FL", "IL", "TX"],
        horizontal=True,
        key="state_drill",
        label_visibility="collapsed",
    )
    sda = state_top_accounts[state_top_accounts["State"] == drill_state].copy()
    sda["Chg vs LM"] = sda["Dec Cases"] - sda["Nov Cases"]
    sda["% Growth"] = sda.apply(
        lambda r: ((r["Dec Cases"] - r["Nov Cases"]) / r["Nov Cases"] * 100) if r["Nov Cases"] > 0 else (float("inf") if r["Dec Cases"] > 0 else 0),
        axis=1,
    )
    sda = sda.sort_values("YTD Cases", ascending=False)
    st.dataframe(
        sda[["Account", "Premise", "YTD Cases", "YTD PODs", "Oct Cases", "Nov Cases", "Dec Cases"]],
        use_container_width=True, hide_index=True, height=480,
        column_config={
            "YTD Cases": st.column_config.NumberColumn("YTD Cases", format="%.2f"),
            "YTD PODs":  st.column_config.NumberColumn("YTD PODs", format="%d"),
            "Oct Cases": st.column_config.NumberColumn("Oct",     format="%.2f"),
            "Nov Cases": st.column_config.NumberColumn("Nov",     format="%.2f"),
            "Dec Cases": st.column_config.NumberColumn("Dec MTD", format="%.2f"),
        },
    )

    # ── Top 10 Restaurants / Bars ──
    st.markdown("<br>", unsafe_allow_html=True)
    section_title("Top 10 Restaurants & Bars by YTD Depletions")
    st.caption(f"On-premise restaurants, bars, and fine-dining accounts · sorted by YTD cases · as of {DEPLETION_AS_OF} · Samples excluded")
    st.dataframe(
        top_restaurants_bars[["Rank", "Restaurant", "City", "State", "Chain", "Channel", "YTD Cases", "Oct", "Nov", "Dec"]],
        use_container_width=True, hide_index=True, height=560,
        column_config={
            "Rank":      st.column_config.NumberColumn("Rank", format="%d"),
            "YTD Cases": st.column_config.NumberColumn("YTD Cases", format="%.2f"),
            "Oct":       st.column_config.NumberColumn("Oct", format="%.2f"),
            "Nov":       st.column_config.NumberColumn("Nov", format="%.2f"),
            "Dec":       st.column_config.NumberColumn("Dec MTD", format="%.2f"),
        },
    )

    # Trade channel breakdown — Jan through current, with MTD + %vs Jul same-period
    st.markdown("<br>", unsafe_allow_html=True)

    def _tc_with_mom(df):
        """Add '% vs LM' (Nov → Dec MTD, or Oct → Nov when Dec = 0) column."""
        out = df.copy()
        out["% vs LM"] = out.apply(
            lambda r: ((r["Dec"] - r["Nov"]) / r["Nov"] * 100) if r["Nov"] > 0 else (float("inf") if r["Dec"] > 0 else 0),
            axis=1,
        )
        return out

    _tc_cols = ["Trade Channel", "YTD Cases", "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec", "% vs LM"]
    _tc_colcfg = {
        "YTD Cases": st.column_config.NumberColumn("YTD Cases", format="%.2f"),
        "Jan": st.column_config.NumberColumn("Jan", format="%.2f"),
        "Feb": st.column_config.NumberColumn("Feb", format="%.2f"),
        "Mar": st.column_config.NumberColumn("Mar", format="%.2f"),
        "Apr": st.column_config.NumberColumn("Apr", format="%.2f"),
        "May": st.column_config.NumberColumn("May", format="%.2f"),
        "Jun": st.column_config.NumberColumn("Jun", format="%.2f"),
        "Jul": st.column_config.NumberColumn("Jul", format="%.2f"),
        "Aug": st.column_config.NumberColumn("Aug", format="%.2f"),
        "Sep": st.column_config.NumberColumn("Sep", format="%.2f"),
        "Oct": st.column_config.NumberColumn("Oct", format="%.2f"),
        "Nov": st.column_config.NumberColumn("Nov", format="%.2f"),
        "Dec": st.column_config.NumberColumn("Dec MTD", format="%.2f"),
        "% vs LM": st.column_config.NumberColumn("% Dec MTD vs Nov", format="%+.1f%%"),
    }

    section_title("Off-Premise by Trade Channel")
    st.caption(f"As of {DEPLETION_AS_OF} · Jan → Nov final · Dec MTD (35% of month) · '% Dec MTD vs Nov' compares partial Dec cases to the full prior month. Samples / internal excluded.")
    tc_off = _tc_with_mom(off_trade_channels)
    st.dataframe(tc_off[_tc_cols], use_container_width=True, hide_index=True, height=360, column_config=_tc_colcfg)

    section_title("On-Premise by Trade Channel")
    st.caption(f"As of {DEPLETION_AS_OF} · Jan → Nov final · Dec MTD (35% of month) · '% Dec MTD vs Nov' compares partial Dec cases to the full prior month. Samples / internal excluded.")
    tc_on = _tc_with_mom(on_trade_channels)
    st.dataframe(tc_on[_tc_cols], use_container_width=True, hide_index=True, height=360, column_config=_tc_colcfg)

    # Top 15 accounts - toggleable (Overall / On / Off)
    st.markdown("<br>", unsafe_allow_html=True)
    section_title("Top 15 Accounts by YTD Depletions")
    st.caption(f"As of {DEPLETION_AS_OF} · Oct & Nov final · Dec MTD through 12/11 · Samples / internal accounts excluded · Source: Ethica depletion report")

    acct_view = st.radio(
        "Account view",
        ["Overall", "On-Premise", "Off-Premise"],
        horizontal=True,
        key="acct_view_toggle",
        label_visibility="collapsed",
    )
    if acct_view == "On-Premise":
        ta_filt = top_accounts[top_accounts["Premise"] == "On"].copy()
    elif acct_view == "Off-Premise":
        ta_filt = top_accounts[top_accounts["Premise"] == "Off"].copy()
    else:
        ta_filt = top_accounts.copy()
    ta_filt = ta_filt.sort_values("YTD Cases", ascending=False).head(15).reset_index(drop=True)

    # Top 15 chart
    st.plotly_chart(
        bar_chart(ta_filt, "Account", "YTD Cases", horizontal=True),
        use_container_width=True,
    )

    acct_display = ta_filt[["Account", "Premise", "States", "YTD Cases", "YTD PODs", "Oct Cases", "Nov Cases", "Dec Cases"]].copy()
    st.dataframe(
        acct_display, use_container_width=True, hide_index=True, height=560,
        column_config={
            "YTD Cases": st.column_config.NumberColumn("YTD Cases", format="%.2f"),
            "YTD PODs":  st.column_config.NumberColumn("YTD PODs", format="%d"),
            "Oct Cases": st.column_config.NumberColumn("Oct",     format="%.2f"),
            "Nov Cases": st.column_config.NumberColumn("Nov",     format="%.2f"),
            "Dec Cases": st.column_config.NumberColumn("Dec MTD", format="%.2f"),
        },
    )

    # ── IRI RETAIL SCAN DATA — 12-week trend ──
    st.markdown("<br>", unsafe_allow_html=True)
    section_title("IRI Retail Scan — Weekly Trend")
    st.caption(
        f"IRI panel data provided by Ethica · latest week ending {IRI_AS_OF} · "
        f"Note: IRI's 'Stores Selling' is the scanned-panel store count, distinct from our full POD universe."
    )

    _iri_latest = iri_df.iloc[-1]
    ir1, ir2, ir3, ir4, ir5 = st.columns(5)
    with ir1:
        st.markdown(kpi("Dollar Sales (Latest 52-wk)", f"${_iri_latest['dollar_sales']:,.0f}",
                         f"Wk ending {_iri_latest['week_ending'].strftime('%m/%d/%y')}", dark=True), unsafe_allow_html=True)
    with ir2:
        st.markdown(kpi("Unit Sales", f"{int(_iri_latest['unit_sales']):,}",
                         f"9L equiv: {int(_iri_latest['volume_sales']):,}"), unsafe_allow_html=True)
    with ir3:
        st.markdown(kpi("Stores Selling", f"{int(_iri_latest['stores_selling']):,}",
                         f"{_iri_latest['cat_wtd_dist']:.2f}% category weighted"), unsafe_allow_html=True)
    with ir4:
        st.markdown(kpi("Avg Weekly $/Store", f"${_iri_latest['avg_wk_dollars_per_store']:.2f}",
                         f"{_iri_latest['avg_wk_units_per_store']:.2f} units/store"), unsafe_allow_html=True)
    with ir5:
        st.markdown(kpi("Weeks in Distribution", f"{int(_iri_latest['weeks_in_dist'])}",
                         f"Base price ${_iri_latest['wtd_avg_base_price']:.2f}"), unsafe_allow_html=True)

    # Compact trend charts — dollar sales, stores selling, and velocity
    ic1, ic2 = st.columns(2)
    with ic1:
        section_title("Dollar Sales · Stores Selling (weekly)")
        st.plotly_chart(
            dual_axis_line(iri_df, "week_ending", "dollar_sales", "stores_selling",
                            "Dollar Sales ($)", "Stores Selling"),
            use_container_width=True,
        )
    with ic2:
        section_title("Category Weighted Distribution · Avg $/Store")
        st.plotly_chart(
            dual_axis_line(iri_df, "week_ending", "cat_wtd_dist", "avg_wk_dollars_per_store",
                            "Cat Wtd Dist (%)", "Avg $/Store"),
            use_container_width=True,
        )

    # Full weekly table
    st.markdown("<br>", unsafe_allow_html=True)
    section_title("Weekly IRI Detail")
    iri_display = iri_df[[
        "week_ending", "dollar_sales", "unit_sales", "volume_sales",
        "stores_selling", "cat_wtd_dist",
        "avg_wk_dollars_per_store", "avg_wk_units_per_store",
        "wtd_avg_base_price", "wtd_avg_pct_price_reduction",
        "pct_any_merch", "weeks_in_dist",
    ]].copy()
    iri_display.columns = [
        "Week Ending", "$ Sales", "Units", "Volume (9L)",
        "Stores", "Cat Wtd Dist %",
        "Avg Wk $/Store", "Avg Wk Units/Store",
        "Base $", "Avg % Price Reduction",
        "% Volume on Merch", "Wks in Dist",
    ]
    iri_display["Week Ending"] = iri_display["Week Ending"].dt.strftime("%Y-%m-%d")
    st.dataframe(iri_display, use_container_width=True, height=420, hide_index=True)


# ══════════════════════════════════════════════════════════════════════════════
# POD ORDER RECENCY — all PODs flagged by last order date
# ══════════════════════════════════════════════════════════════════════════════
elif active_tab == "POD Recency":
    st.caption(f"📅 Depletion data as of **{DEPLETION_AS_OF}** · Samples / internal accounts excluded · Source: Ethica weekly snapshots")

    section_title("POD Order Recency — Active vs Inactive")
    st.caption(
        f"All {len(pod_recency_df):,} PODs bucketed by days since last order (samples excluded). "
        f"🟢 **Active** = ordered within 60 days · 🟡 **Warming** = 60–90 days · 🔴 **Stale** = 90+ days. "
        f"Lead metric is the Active share — the percentage of our POD universe still buying on a regular cadence. "
        f"Built from weekly Ethica snapshots (earliest: {POD_RECENCY_EARLIEST_SNAPSHOT})."
    )

    n_red = int((pod_recency_df["status"] == "Red").sum())
    n_yel = int((pod_recency_df["status"] == "Yellow").sum())
    n_grn = int((pod_recency_df["status"] == "Green").sum())
    n_total_recency = len(pod_recency_df)
    pct_active   = round(n_grn / n_total_recency * 100, 1) if n_total_recency else 0
    pct_warming  = round(n_yel / n_total_recency * 100, 1) if n_total_recency else 0
    pct_stale    = round(n_red / n_total_recency * 100, 1) if n_total_recency else 0
    pct_inactive = round(100 - pct_active, 1)

    # ── PERCENTAGE-first KPI strip ─────────────────────────────────────────
    rk1, rk2, rk3, rk4, rk5 = st.columns(5)
    with rk1:
        st.markdown(kpi("Total Active PODs", f"{n_total_recency:,}", "Samples excluded", dark=True), unsafe_allow_html=True)
    with rk2:
        st.markdown(kpi("🟢 % Active (≤60d)", f"{pct_active:.1f}%",
                         f"{n_grn:,} PODs still ordering on cadence"), unsafe_allow_html=True)
    with rk3:
        st.markdown(kpi("🟡 % Warming (60–90d)", f"{pct_warming:.1f}%",
                         f"{n_yel:,} PODs — call this week"), unsafe_allow_html=True)
    with rk4:
        st.markdown(kpi("🔴 % Stale (90+d)", f"{pct_stale:.1f}%",
                         f"{n_red:,} PODs lapsed — reorder recovery"), unsafe_allow_html=True)
    with rk5:
        st.markdown(kpi("% Inactive (combined)", f"{pct_inactive:.1f}%",
                         f"{n_yel + n_red:,} PODs not ordered in 60+ days"), unsafe_allow_html=True)

    # ── Active-vs-Inactive hero donut ──────────────────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    rc1, rc2 = st.columns([1, 1.3])
    with rc1:
        section_title("Active vs Inactive")
        _donut = go.Figure(data=[go.Pie(
            labels=["🟢 Active (≤60d)", "🟡 Warming (60–90d)", "🔴 Stale (90+d)"],
            values=[n_grn, n_yel, n_red],
            hole=0.55,
            marker=dict(colors=[RED, "#e9b949", "#7f1d1d"]),
            textinfo="label+percent",
            textfont=dict(size=12, color=TEXT_DARK),
            sort=False,
        )])
        _donut.update_layout(
            showlegend=False,
            margin=dict(l=10, r=10, t=10, b=10),
            height=320,
            paper_bgcolor=WHITE,
            annotations=[dict(text=f"<b>{pct_active:.1f}%</b><br><span style='font-size:11px'>ACTIVE</span>",
                              x=0.5, y=0.5, font=dict(size=22, color=RED), showarrow=False)],
        )
        st.plotly_chart(_donut, use_container_width=True)
    with rc2:
        section_title("% Active by State (top 15)")
        _by_state = (pod_recency_df
            .assign(_is_active=lambda d: (d["status"] == "Green").astype(int))
            .groupby("state", as_index=False)
            .agg(total=("account", "size"), active=("_is_active", "sum"))
        )
        _by_state["% Active"] = (_by_state["active"] / _by_state["total"] * 100).round(1)
        _by_state = _by_state[_by_state["total"] >= 10].sort_values("% Active", ascending=False).head(15)
        _by_state.columns = ["State", "Total PODs", "Active PODs", "% Active"]
        st.dataframe(
            _by_state, use_container_width=True, hide_index=True, height=320,
            column_config={
                "Total PODs":  st.column_config.NumberColumn("Total PODs", format="%d"),
                "Active PODs": st.column_config.NumberColumn("Active PODs", format="%d"),
                "% Active":    st.column_config.ProgressColumn("% Active", format="%.1f%%", min_value=0, max_value=100),
            },
        )

    # ── % Active by Premise and Channel ────────────────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    rc3, rc4 = st.columns(2)
    with rc3:
        section_title("% Active by Premise")
        _by_prem = (pod_recency_df
            .assign(_is_active=lambda d: (d["status"] == "Green").astype(int))
            .groupby("premise", as_index=False)
            .agg(total=("account", "size"), active=("_is_active", "sum"))
        )
        _by_prem["% Active"] = (_by_prem["active"] / _by_prem["total"] * 100).round(1)
        _by_prem.columns = ["Premise", "Total PODs", "Active PODs", "% Active"]
        st.dataframe(
            _by_prem.sort_values("% Active", ascending=False),
            use_container_width=True, hide_index=True, height=160,
            column_config={
                "Total PODs":  st.column_config.NumberColumn("Total PODs", format="%d"),
                "Active PODs": st.column_config.NumberColumn("Active PODs", format="%d"),
                "% Active":    st.column_config.ProgressColumn("% Active", format="%.1f%%", min_value=0, max_value=100),
            },
        )
    with rc4:
        section_title("% Active by Channel (top 10 by POD count)")
        _by_chan = (pod_recency_df
            .assign(_is_active=lambda d: (d["status"] == "Green").astype(int))
            .groupby("channel", as_index=False)
            .agg(total=("account", "size"), active=("_is_active", "sum"))
        )
        _by_chan["% Active"] = (_by_chan["active"] / _by_chan["total"] * 100).round(1)
        _by_chan = _by_chan[_by_chan["total"] >= 20].sort_values("total", ascending=False).head(10)
        _by_chan.columns = ["Channel", "Total PODs", "Active PODs", "% Active"]
        st.dataframe(
            _by_chan, use_container_width=True, hide_index=True, height=360,
            column_config={
                "Total PODs":  st.column_config.NumberColumn("Total PODs", format="%d"),
                "Active PODs": st.column_config.NumberColumn("Active PODs", format="%d"),
                "% Active":    st.column_config.ProgressColumn("% Active", format="%.1f%%", min_value=0, max_value=100),
            },
        )

    st.markdown("<br>", unsafe_allow_html=True)
    section_title("Full Account List — filter + search")
    st.markdown(f"<p style='margin:8px 0; font-size:13px; color:#6b7280;'><strong>At-risk:</strong> {n_red + n_yel:,} PODs ({pct_inactive:.1f}%) haven't ordered in 60+ days.</p>", unsafe_allow_html=True)

    # Filters
    rec_states = sorted(v for v in pod_recency_df["state"].unique() if v and str(v) != "nan")
    rec_premises = sorted(v for v in pod_recency_df["premise"].unique() if v and str(v) != "nan")
    rc1, rc2, rc3, rc4 = st.columns([1.2, 1.4, 1.4, 1.6])
    with rc1:
        rec_status = st.multiselect("Status", ["Red", "Yellow", "Green"], default=["Red", "Yellow"], key="rec_status")
    with rc2:
        rec_state_filt = st.multiselect("State", rec_states, default=rec_states, key="rec_state_filt")
    with rc3:
        rec_prem_filt = st.multiselect("Premise", rec_premises, default=rec_premises, key="rec_prem_filt")
    with rc4:
        rec_search = st.text_input("Search account / city / chain", key="rec_search", placeholder="e.g. Marvito, Asheville, Eataly")

    rec_filt = pod_recency_df.copy()
    if rec_status:
        rec_filt = rec_filt[rec_filt["status"].isin(rec_status)]
    if rec_state_filt:
        rec_filt = rec_filt[rec_filt["state"].isin(rec_state_filt)]
    if rec_prem_filt:
        rec_filt = rec_filt[rec_filt["premise"].isin(rec_prem_filt)]
    if rec_search:
        s = rec_search.strip().lower()
        mask = (
            rec_filt["account"].astype(str).str.lower().str.contains(s, na=False) |
            rec_filt["city"].astype(str).str.lower().str.contains(s, na=False) |
            rec_filt["chain"].astype(str).str.lower().str.contains(s, na=False)
        )
        rec_filt = rec_filt[mask]

    st.caption(f"Showing **{len(rec_filt):,}** of {n_total_recency:,} PODs")

    rec_display = rec_filt[["account", "city", "state", "premise", "chain", "channel", "ytd_cases", "last_order_date", "days_since", "status"]].copy()
    rec_display.columns = ["Account", "City", "State", "Premise", "Chain", "Channel", "YTD Cases", "Last Order", "Days Since", "Status"]

    def _row_color(row):
        s = row["Status"]
        if s == "Red":
            return ["background-color: #fee2e2; color: #7f1d1d"] * len(row)
        if s == "Yellow":
            return ["background-color: #fef3c7; color: #78350f"] * len(row)
        return ["background-color: #dcfce7; color: #14532d"] * len(row)

    styled = (rec_display.style
              .apply(_row_color, axis=1)
              .format({"YTD Cases": "{:,.2f}", "Days Since": "{:,}"})
              .hide(axis="index"))
    st.dataframe(styled, use_container_width=True, height=650)


# ══════════════════════════════════════════════════════════════════════════════
# SAMPLE TRACKING — Lucci-funded vs Ethica-funded
# ══════════════════════════════════════════════════════════════════════════════
elif active_tab == "Sample Tracking":
    st.caption(
        f"📅 Sample snapshot as of **{SAMPLES_AS_OF}** (older than the depletion feed at {DEPLETION_AS_OF}; "
        f"monthly bucket columns below reflect Aug–Oct 2026 — a refresh of the sample extractor is pending). "
        f"Source: Ethica weekly snapshots."
    )

    section_title("Sample Tracking — Lucci vs. Ethica-funded")
    st.caption(
        f"Cases we exclude from depletions as samples, categorized by who funded them. "
        f"Note: {SAMPLES_NOTE}"
    )

    # 3-KPI summary — Lucci / Ethica / Total
    lucci_row  = samples_by_funded_df[samples_by_funded_df["funded_by"] == "Lucci"]
    ethica_row = samples_by_funded_df[samples_by_funded_df["funded_by"] == "Ethica"]
    lucci_ytd   = float(lucci_row["ytd_cases"].iloc[0])  if len(lucci_row)  else 0
    ethica_ytd  = float(ethica_row["ytd_cases"].iloc[0]) if len(ethica_row) else 0
    lucci_ct    = int(lucci_row["accounts"].iloc[0])  if len(lucci_row)  else 0
    ethica_ct   = int(ethica_row["accounts"].iloc[0]) if len(ethica_row) else 0
    smp1, smp2, smp3 = st.columns(3)
    with smp1:
        st.markdown(kpi("Lucci-funded samples", f"{lucci_ytd:,.2f}",
                         f"{lucci_ct} accounts · marketing / activations", dark=True), unsafe_allow_html=True)
    with smp2:
        st.markdown(kpi("Ethica-funded samples", f"{ethica_ytd:,.2f}",
                         f"{ethica_ct} accounts · supplier arm / distributor / reps"), unsafe_allow_html=True)
    with smp3:
        total = lucci_ytd + ethica_ytd
        _gross_depl = _POD_YTD_CASES + total
        st.markdown(kpi("Total sample volume YTD", f"{total:,.2f}",
                         f"~{(total / _gross_depl * 100):.1f}% of gross depletions ({_gross_depl:,.0f} cs)" if _gross_depl > 0 else ""), unsafe_allow_html=True)

    # Breakdown by bucket
    st.markdown("<br>", unsafe_allow_html=True)
    section_title("Sample Breakdown by Bucket")
    st.caption("Click any column to sort. Each bucket represents a distinct sample-funding source.")
    smpl_display = samples_by_bucket_df[["label", "funded_by", "accounts", "ytd_cases",
                                          "aug", "sep", "oct"]].copy()
    smpl_display.columns = ["Bucket", "Funded By", "Accounts", "YTD Cases", "Aug", "Sep", "Oct"]
    st.dataframe(
        smpl_display, use_container_width=True, hide_index=True, height=280,
        column_config={
            "Accounts": st.column_config.NumberColumn("Accounts", format="%d"),
            "YTD Cases": st.column_config.NumberColumn("YTD Cases", format="%.2f"),
            "Aug": st.column_config.NumberColumn("Aug", format="%.2f"),
            "Sep": st.column_config.NumberColumn("Sep", format="%.2f"),
            "Oct": st.column_config.NumberColumn("Oct", format="%.2f"),
        },
    )

    # Top sample accounts
    st.markdown("<br>", unsafe_allow_html=True)
    section_title("Top Sample-Tagged Accounts (YTD)")
    top_smp = samples_top_accts_df[["account", "state", "trade_channel", "label", "funded_by", "ytd_cases"]].copy()
    top_smp.columns = ["Account", "State", "Channel", "Bucket", "Funded By", "YTD Cases"]
    st.dataframe(
        top_smp, use_container_width=True, hide_index=True, height=480,
        column_config={"YTD Cases": st.column_config.NumberColumn("YTD Cases", format="%.2f")},
    )


# ══════════════════════════════════════════════════════════════════════════════
# ACCOUNT EXPLORER — full account-level performance with YTD + monthly rollups
# ══════════════════════════════════════════════════════════════════════════════
elif active_tab == "Account Explorer":
    st.caption(f"📅 Depletion data as of **{DEPLETION_AS_OF}** · Samples / internal accounts excluded · Source: Ethica weekly snapshots")

    section_title("Account Explorer — Search by name, premise, type, state")
    st.caption(
        f"All {len(pod_recency_df):,} active accounts (samples excluded) with YTD cases and full monthly rollup through {DEPLETION_AS_OF}. "
        f"Filter by any combination below. Table is sortable by clicking column headers."
    )

    # Clean 'nan' premise values (a small number of UNCLASSIFIED accounts have
    # no premise assigned in Ethica's raw data — treat as OFF-premise for
    # filter purposes rather than showing 'nan' as a chip)
    _pod_df = pod_recency_df.copy()
    _pod_df["premise"] = _pod_df["premise"].replace(["nan", "NaN"], "OFF")
    ae_states = sorted(v for v in _pod_df["state"].unique() if v and str(v) != "nan")
    ae_channels = sorted(v for v in _pod_df["channel"].unique() if v and str(v) != "nan")
    ae_premises = sorted(v for v in _pod_df["premise"].unique() if v and str(v) != "nan")

    ae_search = st.text_input(
        "Search account / chain / city",
        key="ae_search",
        placeholder="e.g. Eataly, Wine.com, Chicago, Buona Forchetta",
    )

    aef_3, aef_4, aef_5 = st.columns(3)
    with aef_3:
        ae_prem = st.multiselect("Premise", ae_premises, default=ae_premises, key="ae_prem")
    with aef_4:
        ae_chn = st.multiselect("Trade Channel", ae_channels, default=ae_channels, key="ae_chn")
    with aef_5:
        ae_state = st.multiselect("State", ae_states, default=ae_states, key="ae_state")

    ae_filt = _pod_df.copy()
    if ae_prem:
        ae_filt = ae_filt[ae_filt["premise"].isin(ae_prem)]
    if ae_chn:
        ae_filt = ae_filt[ae_filt["channel"].isin(ae_chn)]
    if ae_state:
        ae_filt = ae_filt[ae_filt["state"].isin(ae_state)]
    if ae_search:
        s = ae_search.strip().lower()
        mask = (
            ae_filt["account"].astype(str).str.lower().str.contains(s, na=False) |
            ae_filt["chain"].astype(str).str.lower().str.contains(s, na=False) |
            ae_filt["city"].astype(str).str.lower().str.contains(s, na=False)
        )
        ae_filt = ae_filt[mask]

    # Summary metrics for the current filter
    ae_cases = ae_filt["ytd_cases"].sum()
    ae_dec_cases = ae_filt["dec26"].sum() if "dec26" in ae_filt.columns else 0
    ae_count = len(ae_filt)
    ae_states_filt = ae_filt["state"].nunique()
    aek1, aek2, aek3, aek4, aek5 = st.columns(5)
    with aek1:
        st.markdown(kpi("Accounts (filtered)", f"{ae_count:,}", f"of {len(pod_recency_df):,} total", dark=True), unsafe_allow_html=True)
    with aek2:
        st.markdown(kpi("Filtered YTD Cases", f"{ae_cases:,.2f}", f"Across {ae_states_filt} state(s)"), unsafe_allow_html=True)
    with aek3:
        st.markdown(kpi("Dec MTD Cases", f"{ae_dec_cases:,.2f}", f"Through {DEPLETION_AS_OF} (35% of month)"), unsafe_allow_html=True)
    with aek4:
        active = int((ae_filt["status"] == "Green").sum())
        st.markdown(kpi("🟢 Active (≤60d)", f"{active:,}", f"{round(active/max(ae_count,1)*100,1)}% of filtered"), unsafe_allow_html=True)
    with aek5:
        stale = int((ae_filt["status"] == "Red").sum())
        st.markdown(kpi("🔴 Stale (90+d)", f"{stale:,}", f"{round(stale/max(ae_count,1)*100,1)}% of filtered"), unsafe_allow_html=True)

    # Prep display DataFrame — sortable via st.dataframe native click-to-sort
    ae_display = ae_filt[[
        "account", "city", "state", "premise", "chain", "channel",
        "ytd_cases", "oct", "nov26", "dec26",
        "last_order_date", "days_since", "status",
    ]].copy()
    ae_display.columns = [
        "Account", "City", "State", "Premise", "Chain", "Channel",
        "YTD Cases", "Oct", "Nov", "Dec MTD",
        "Last Order", "Days Since", "Status",
    ]
    ae_display = ae_display.sort_values("YTD Cases", ascending=False)

    st.markdown(f"<p style='margin:4px 0; font-size:13px; color:#6b7280;'>Showing <strong>{len(ae_display):,}</strong> of {len(pod_recency_df):,} accounts · click column headers to sort</p>", unsafe_allow_html=True)
    st.dataframe(
        ae_display,
        use_container_width=True, height=650, hide_index=True,
        column_config={
            "YTD Cases": st.column_config.NumberColumn("YTD Cases", format="%.2f"),
            "Oct":       st.column_config.NumberColumn("Oct", format="%.2f"),
            "Nov":       st.column_config.NumberColumn("Nov", format="%.2f"),
            "Dec MTD":   st.column_config.NumberColumn("Dec MTD", format="%.2f"),
            "Days Since": st.column_config.NumberColumn("Days Since", format="%d"),
        },
    )


# ══════════════════════════════════════════════════════════════════════════════
# CIRCANA — retail-scan panel data (chain-level sell-through)
# ══════════════════════════════════════════════════════════════════════════════
elif active_tab == "Circana":
    if not CIRCANA_LOADED:
        st.warning("No Circana data loaded. Drop the latest 'Circana Lucci - Chains.xlsx' into Downloads and re-run the extractor.")
    else:
        st.caption(
            f"📅 Circana retail-scan data as of **{CIRCANA_AS_OF}** · Headline aggregate: **{CIRCANA_HEADLINE_GEO}** · "
            f"Captures ~35% of our off-premise, zero on-premise. Use as a scan-level velocity signal; "
            f"Ethica depletions remain the primary source of truth."
        )

        # ── HEADLINE KPI STRIP ─────────────────────────────────────────────────
        h = CIRCANA_HEADLINE
        c1, c2, c3, c4, c5 = st.columns(5)
        with c1:
            st.markdown(kpi("Scanned Cases (L52W)",
                             f"{h['L52W']['cases']:,.0f}",
                             f"${h['L52W']['dollars']:,.0f} · ends {CIRCANA_AS_OF}", dark=True), unsafe_allow_html=True)
        with c2:
            st.markdown(kpi("Stores Selling (L52W)",
                             f"{h['L52W']['stores']:,}",
                             f"{h['L52W']['wks_in_dist']} weeks in distribution"), unsafe_allow_html=True)
        with c3:
            st.markdown(kpi("$ / Store / Week",
                             f"${h['L52W']['vel_$_wk']:.2f}",
                             f"L4W: ${h['L4W']['vel_$_wk']:.2f}"), unsafe_allow_html=True)
        with c4:
            # Momentum: L4W rate vs L13W rate (short-term signal — recent 4 wks
            # already included in the 13-wk mean, so a small +% means acceleration)
            rate_4  = h['L4W']['rate_cases_wk']
            rate_13 = h['L13W']['rate_cases_wk']
            delta_13 = ((rate_4 / rate_13) - 1) * 100 if rate_13 > 0 else 0
            st.markdown(kpi(f"L4W Rate (cases/wk)",
                             f"{rate_4:.1f}",
                             f"{delta_13:+.1f}% vs L13W trailing avg ({rate_13:.1f}/wk)"), unsafe_allow_html=True)
        with c5:
            st.markdown(kpi("Avg Retail (per 750ml)",
                             f"${h['L52W']['price_750']:.2f}",
                             "Hitting target ~$20"), unsafe_allow_html=True)

        # ── ACCELERATION vs DORMANCY — the two most actionable signals ────────
        st.markdown("<br>", unsafe_allow_html=True)
        section_title("Chains · Buckets by signal")
        st.caption(
            "**ACCELERATING** = L4W velocity ≥15% above L13W rate (invest here). "
            "**DORMANT** = store count down ≥20% but velocity holding — a REORDER breakdown, not a demand problem (call the distributor). "
            "**DECLINING** = velocity down ≥15% with stable store base (consumer-pull problem). "
            "**HEALTHY** = steady. "
            "Click column headers to sort."
        )

        cc = circana_chains_df.copy()
        # Unpack the Ethica cross-reference columns from the nested dict so they're
        # sortable in the dataframe. 'ethica' is a dict (or None for Circana-only).
        def _ex(row, key, default=None):
            d = row.get('ethica')
            return d.get(key, default) if isinstance(d, dict) else default
        cc['ethica_ytd']      = cc.apply(lambda r: _ex(r, 'ytd_cases'), axis=1)
        cc['ethica_stores']   = cc.apply(lambda r: _ex(r, 'stores'), axis=1)
        cc['ethica_sep']      = cc.apply(lambda r: _ex(r, 'sep_cases'), axis=1)
        cc['ethica_oct']      = cc.apply(lambda r: _ex(r, 'oct_cases'), axis=1)
        # Coverage ratio for a quick "how much of this chain does Circana capture?"
        cc['circana_coverage_pct'] = cc.apply(
            lambda r: (r['cases_L52W'] / r['ethica_ytd'] * 100) if r['ethica_ytd'] and r['ethica_ytd'] > 0 else None,
            axis=1,
        )

        # Visible columns + label polish — use the UNIFIED display_name
        display_cols = {
            'display_name': 'Account',
            'bucket': 'Signal',
            'cases_L52W':    'Circana Cases (L52W)',
            'cases_L4W':     'Circana Cases (L4W)',
            'rate_cases_4w': 'L4W Rate (cases/wk)',
            'momentum_pct_vs_13w': 'Momentum % (L4W vs L13W)',
            'stores_L52W':   'Circana Stores (L52W)',
            'stores_L4W':    'Circana Stores (L4W)',
            'stores_delta':  'Store Δ (L4W vs L52W)',
            'ethica_ytd':    'Ethica YTD Cases',
            'ethica_stores': 'Ethica Stores (YTD)',
            'ethica_sep':    'Ethica Sep Cases',
            'ethica_oct':    'Ethica Oct Cases',
            'circana_coverage_pct': 'Circana % of Ethica',
            'vel_$_per_store_wk_L4W': '$/Store/Wk (L4W)',
            'price_750':     'Avg $/750ml',
        }

        # Default view: ACCELERATING + DORMANT first (actionable), rest below
        bucket_order = ['ACCELERATING','DORMANT','DECLINING','DECLINING_HARD','HEALTHY','CONCENTRATING','NEW','LOW_VOLUME']
        cc['_sort'] = cc['bucket'].map({b:i for i,b in enumerate(bucket_order)}).fillna(99)
        cc_sorted = cc.sort_values(['_sort', 'cases_L52W'], ascending=[True, False]).drop(columns=['_sort'])

        st.dataframe(
            cc_sorted[list(display_cols)].rename(columns=display_cols),
            use_container_width=True, hide_index=True, height=560,
            column_config={
                'Account': st.column_config.TextColumn('Account', help='Unified display name — same account references across Circana and Ethica.'),
                'Signal':  st.column_config.TextColumn('Signal'),
                'Circana Cases (L52W)': st.column_config.NumberColumn('Circana Cases (L52W)', format='%.1f'),
                'Circana Cases (L4W)':  st.column_config.NumberColumn('Circana Cases (L4W)',  format='%.1f'),
                'L4W Rate (cases/wk)':  st.column_config.NumberColumn('L4W Rate (cases/wk)',  format='%.2f'),
                'Momentum % (L4W vs L13W)': st.column_config.NumberColumn('Momentum (L4W vs L13W)', format='%+.1f%%'),
                'Circana Stores (L52W)': st.column_config.NumberColumn('Circana Stores (L52W)', format='%d'),
                'Circana Stores (L4W)':  st.column_config.NumberColumn('Circana Stores (L4W)',  format='%d'),
                'Store Δ (L4W vs L52W)': st.column_config.NumberColumn('Store Δ (L4W vs L52W)', format='%+d'),
                'Ethica YTD Cases':      st.column_config.NumberColumn('Ethica YTD Cases', format='%.1f', help='Depletions from Ethica — our primary source of truth.'),
                'Ethica Stores (YTD)':   st.column_config.NumberColumn('Ethica Stores (YTD)', format='%d'),
                'Ethica Sep Cases':      st.column_config.NumberColumn('Ethica Sep', format='%.1f'),
                'Ethica Oct Cases':      st.column_config.NumberColumn('Ethica Oct', format='%.1f'),
                'Circana % of Ethica':   st.column_config.NumberColumn('Circana % of Ethica', format='%.0f%%', help='What % of our Ethica depletions does Circana capture for this account?'),
                '$/Store/Wk (L4W)':      st.column_config.NumberColumn('$/Store/Wk (L4W)', format='$%.2f'),
                'Avg $/750ml':           st.column_config.NumberColumn('Avg $/750ml', format='$%.2f'),
            },
        )
        st.caption(
            "⚖️  **Reading the cross-reference:** Circana ≠ Ethica by design. Ethica = cases *shipped by distributor* "
            "(what we invoice). Circana = cases *scanned at register* (what consumers bought). Ethica numbers are higher because of "
            "store inventory, non-scanned promo, and chain accounts aggregated at warehouse level. The 'Circana % of Ethica' column "
            "is a coverage ratio, not a performance measure. For state liquor aggregates, Ethica is broader (all off-prem accounts) "
            "than Circana's liquor-store panel."
        )

        # ── CALL LIST — the chains worth a phone call this week ────────────────
        st.markdown("<br>", unsafe_allow_html=True)
        section_title("This week's call list")
        st.caption(
            "⚠️  **Always cross-check against Ethica depletions before calling.** "
            "The DORMANT signal measures 'stores that scanned ≥1 bottle in the last 4 weeks' — "
            "a chain whose stores order Lucci every 6-8 weeks will register as dormant without "
            "any real distribution loss. If Ethica shows the chain's monthly ship volume rising, "
            "it's slow cadence, not a real reorder gap."
        )
        _top_dormant = cc[cc['bucket'] == 'DORMANT'].sort_values('stores_delta').head(3)
        _top_accel   = cc[cc['bucket'] == 'ACCELERATING'].sort_values('rate_cases_4w', ascending=False).head(3)
        colA, colB = st.columns(2)
        with colA:
            st.markdown("**📞 Possible reorder breakdown — verify in Ethica first:**")
            if len(_top_dormant):
                for _, r in _top_dormant.iterrows():
                    # Pull Ethica Sep as the quick cross-check number
                    eth_sep = r['ethica'].get('sep_cases') if isinstance(r.get('ethica'), dict) else None
                    eth_note = f" · Ethica Sep: {eth_sep:.1f}c" if eth_sep is not None else " · no Ethica match"
                    st.markdown(f"- **{r['display_name']}** — stores {r['stores_L52W']}→{r['stores_L4W']} ({r['stores_delta']:+d}){eth_note}")
            else:
                st.caption("No dormancy flags this week.")
        with colB:
            st.markdown("**🔥 Accelerating — double down:**")
            if len(_top_accel):
                for _, r in _top_accel.iterrows():
                    eth_sep = r['ethica'].get('sep_cases') if isinstance(r.get('ethica'), dict) else None
                    eth_note = f" · Ethica Sep: {eth_sep:.1f}c" if eth_sep is not None else " · Circana-only"
                    st.markdown(f"- **{r['display_name']}** — L4W rate {r['rate_cases_4w']:.1f}/wk ({r['momentum_pct_vs_13w']:+.0f}% vs L13W){eth_note}")
            else:
                st.caption("No acceleration flags this week.")

        # ── ETHICA-ONLY CHAINS — accounts invisible to Circana ────────────────
        _ethica_only_df = pd.DataFrame(_circana.get('ethica_only_chains', []))
        if len(_ethica_only_df):
            st.markdown("<br>", unsafe_allow_html=True)
            section_title(f"Top accounts NOT captured by Circana ({len(_ethica_only_df)})")
            st.caption(
                "These chains show up in Ethica depletions but are **not in Circana's scanner panel**. "
                "All velocity/trend changes here are invisible on the Circana tab — monitor them via "
                "Depletions / POD Recency instead. Includes BevMo!, Binny's, Trader Joe's, Wine.com, "
                "Harris Teeter, HEB Central Market, Spec's, and Eataly."
            )
            _rename = {
                'chain': 'Account', 'ytd_cases': 'YTD Cases', 'stores': 'Stores',
                'jul_cases': 'Jul', 'aug_cases': 'Aug', 'sep_cases': 'Sep', 'oct_cases': 'Oct',
            }
            _display_cols = [c for c in ['chain','ytd_cases','stores','jul_cases','aug_cases','sep_cases','oct_cases']
                             if c in _ethica_only_df.columns]
            st.dataframe(
                _ethica_only_df[_display_cols].rename(columns=_rename),
                use_container_width=True, hide_index=True, height=400,
                column_config={
                    'YTD Cases': st.column_config.NumberColumn('YTD Cases', format='%.1f'),
                    'Stores':    st.column_config.NumberColumn('Stores', format='%d'),
                    'Jul':       st.column_config.NumberColumn('Jul', format='%.1f'),
                    'Aug':       st.column_config.NumberColumn('Aug', format='%.1f'),
                    'Sep':       st.column_config.NumberColumn('Sep', format='%.1f'),
                    'Oct':       st.column_config.NumberColumn('Oct', format='%.1f'),
                },
            )

        # ── Weekly headline trend (grows over time as new files land) ──────────
        if len(CIRCANA_HISTORY) >= 2:
            st.markdown("<br>", unsafe_allow_html=True)
            section_title("Weekly headline trend")
            hist_df = pd.DataFrame(CIRCANA_HISTORY)
            hist_df["as_of"] = pd.to_datetime(hist_df["as_of"])
            st.line_chart(hist_df.set_index("as_of")[["headline_cases_L52W", "headline_stores"]])
        else:
            st.caption("_Weekly trend chart will populate as more Circana files are added (need 2+ snapshots)._")

        # ── Methodology / caveats ──────────────────────────────────────────────
        with st.expander("What this data captures (and doesn't)", expanded=False):
            st.markdown(f"""
**Captures:**
{CIRCANA_NOTES.get('what_this_captures', '')}

**Coverage vs Ethica:**
{CIRCANA_NOTES.get('coverage_vs_ethica', '')}

**Reporting lag:**
{CIRCANA_NOTES.get('lag', '')}

**Year-ago warning:**
{CIRCANA_NOTES.get('ya_warning', '')}

**How to read the buckets** (thresholds require ≥10 L52W cases and ≥10 stores for store-based signals; smaller chains default to LOW_VOLUME to avoid false alarms):
- **ACCELERATING** — L4W velocity is at least 15% above the L13W rate. Invest.
- **DORMANT** — Store count dropped ≥20%, but velocity in remaining stores holds. Reorder/distribution breakdown. Call the distributor.
- **DECLINING** — Velocity down ≥15%, stores stable. Consumer-pull problem. Marketing/sampling.
- **DECLINING_HARD** — Both velocity down AND store count down ≥20%. Chain is actively dropping us.
- **CONCENTRATING** — Store count down but velocity holding (not flagged DORMANT because store drop is <20%).
- **HEALTHY** — Everything steady.
- **LOW_VOLUME** — Below the signal thresholds (noise floor). Track but don't act on single-week swings here.

**Deduping applied** so chain rows don't double-count:
- ADUSA family: kept parent "ADUSA Corp" only (dropped Delhaize / Food Lion / Ahold / Giant Martin's — all subsets or duplicates)
- UNFI SuperValu: kept Independents row only (the "Total Enterprise" variant has identical values)
- Albertsons: kept parent "AlbertsonsCo Corp" only (dropped SoCal Pavilions, Haggen Div — subsets)
- State liquor: kept state aggregates only (dropped city-level Boston / Miami / Tampa / Jacksonville / Orlando / Denver / Atlanta — subsets of state).
- Sum of deduped chain rows ≈ 72% of the headline aggregate — gap is regional/outlet aggregates not individually tracked. **Use the headline for totals; use chain rows for signals, not for summing.**
            """)


# ── FOOTER ───────────────────────────────────────────────────────────────────
st.markdown(f'<p class="footer-text">Data Period: Nov 2025 – Dec 2026 MTD &middot; Depletions thru {DEPLETION_AS_OF} &middot; Samples / internal accounts excluded &middot; Lucci Sales Intelligence</p>', unsafe_allow_html=True)
