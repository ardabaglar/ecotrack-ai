import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import json
import urllib.request
import urllib.error

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="EcoTrack AI",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Syne:wght@400;600;800&display=swap');

:root {
    --bg:        #050e07;
    --surface:   #0b1f0f;
    --panel:     #0f2914;
    --border:    #1a4020;
    --green:     #22c55e;
    --lime:      #84cc16;
    --cyan:      #06b6d4;
    --muted:     #4b7a52;
    --text:      #e2f5e6;
    --subtext:   #8ab892;
}

html, body, [data-testid="stAppViewContainer"] {
    background: var(--bg) !important;
    color: var(--text) !important;
    font-family: 'Syne', sans-serif !important;
}

/* Kill default Streamlit whitespace */
.block-container { padding-top: 2rem !important; max-width: 1200px !important; }

/* ── Hero Banner ── */
.hero {
    background: linear-gradient(135deg, #0b1f0f 0%, #0a2a12 60%, #06180a 100%);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 2.5rem 3rem;
    margin-bottom: 2rem;
    position: relative;
    overflow: hidden;
}
.hero::before {
    content: '';
    position: absolute;
    top: -60px; right: -60px;
    width: 240px; height: 240px;
    border-radius: 50%;
    background: radial-gradient(circle, rgba(34,197,94,0.15) 0%, transparent 70%);
    pointer-events: none;
}
.hero-title {
    font-size: clamp(2rem, 5vw, 3.2rem);
    font-weight: 800;
    letter-spacing: -1px;
    background: linear-gradient(90deg, #22c55e, #84cc16, #06b6d4);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin: 0;
    line-height: 1.1;
}
.hero-sub {
    color: var(--subtext);
    margin-top: 0.5rem;
    font-size: 1rem;
    font-family: 'Space Mono', monospace;
    letter-spacing: 0.5px;
}

/* ── Metric Cards ── */
.metric-grid { display: flex; gap: 1rem; flex-wrap: wrap; margin-bottom: 2rem; }
.metric-card {
    flex: 1;
    min-width: 140px;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 1.25rem 1.5rem;
    position: relative;
    overflow: hidden;
}
.metric-card::after {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    background: linear-gradient(90deg, var(--green), var(--lime));
}
.metric-label { font-family: 'Space Mono', monospace; font-size: 0.65rem; color: var(--muted); text-transform: uppercase; letter-spacing: 1.5px; margin-bottom: 0.4rem; }
.metric-value { font-size: 1.9rem; font-weight: 800; color: var(--green); line-height: 1; }
.metric-unit  { font-size: 0.75rem; color: var(--subtext); margin-top: 0.2rem; font-family: 'Space Mono', monospace; }

/* ── Section Headers ── */
.section-header {
    font-size: 0.7rem;
    font-family: 'Space Mono', monospace;
    text-transform: uppercase;
    letter-spacing: 3px;
    color: var(--muted);
    border-bottom: 1px solid var(--border);
    padding-bottom: 0.5rem;
    margin-bottom: 1.25rem;
}

/* ── Score Ring ── */
.score-wrap {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 1.5rem;
    text-align: center;
}

/* ── Recommendation Cards ── */
.rec-card {
    background: var(--panel);
    border: 1px solid var(--border);
    border-left: 3px solid var(--green);
    border-radius: 10px;
    padding: 1rem 1.25rem;
    margin-bottom: 0.75rem;
    transition: border-left-color 0.2s;
}
.rec-card:hover { border-left-color: var(--lime); }
.rec-icon { font-size: 1.2rem; margin-right: 0.5rem; }
.rec-text { color: var(--text); font-size: 0.9rem; line-height: 1.5; }
.rec-tag  { display: inline-block; background: rgba(34,197,94,0.12); color: var(--green);
            font-family: 'Space Mono', monospace; font-size: 0.6rem; letter-spacing: 1px;
            text-transform: uppercase; padding: 2px 8px; border-radius: 4px; margin-bottom: 0.4rem; }

/* ── Streamlit Widgets override ── */
[data-testid="stSlider"] > div > div { background: var(--green) !important; }
div[data-baseweb="slider"] div[role="slider"] { background: var(--lime) !important; }

label, .stSlider label, .stSelectbox label, .stRadio label {
    color: var(--subtext) !important;
    font-family: 'Space Mono', monospace !important;
    font-size: 0.78rem !important;
    text-transform: uppercase !important;
    letter-spacing: 1px !important;
}

div[data-baseweb="select"] div {
    background: var(--surface) !important;
    border-color: var(--border) !important;
    color: var(--text) !important;
}

div[data-baseweb="input"] input {
    background: var(--surface) !important;
    border-color: var(--border) !important;
    color: var(--text) !important;
}

.stNumberInput input {
    background: var(--surface) !important;
    color: var(--text) !important;
    border: 1px solid var(--border) !important;
    border-radius: 8px !important;
    font-family: 'Space Mono', monospace !important;
}

.stButton button {
    background: linear-gradient(135deg, #16a34a, #15803d) !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    font-family: 'Space Mono', monospace !important;
    font-size: 0.8rem !important;
    letter-spacing: 1px !important;
    text-transform: uppercase !important;
    padding: 0.6rem 1.5rem !important;
    transition: opacity 0.2s !important;
}
.stButton button:hover { opacity: 0.85 !important; }

/* ── Footer ── */
.eco-footer {
    text-align: center;
    color: var(--muted);
    font-family: 'Space Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 1px;
    padding: 2rem 0 1rem;
    border-top: 1px solid var(--border);
    margin-top: 3rem;
}
</style>
""", unsafe_allow_html=True)

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <p class="hero-title">🌿 EcoTrack AI</p>
  <p class="hero-sub">// your personal sustainability intelligence dashboard</p>
</div>
""", unsafe_allow_html=True)

# ── Sidebar / Inputs ──────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### 📋 Input Your Data")
    st.markdown("---")

    energy_kwh = st.slider("⚡ Energy Usage (kWh/month)", 0, 1500, 350, 10)
    water_liters = st.slider("💧 Water Usage (L/day)", 0, 600, 150, 5)

    st.markdown("**🚗 Primary Transport**")
    transport = st.selectbox(
        "Transport Mode",
        ["🚶 Walking / Cycling", "🚌 Public Transit", "🚗 Personal Car (Petrol)",
         "⚡ Electric Vehicle", "✈️ Frequent Flying"],
        label_visibility="collapsed"
    )

    st.markdown("**🥗 Diet Type**")
    diet = st.selectbox(
        "Diet",
        ["🌱 Vegan", "🥦 Vegetarian", "🐟 Pescatarian", "🥩 Omnivore", "🍖 Meat-Heavy"],
        label_visibility="collapsed"
    )

    st.markdown("**♻️ Recycling Habits**")
    recycling = st.radio(
        "Recycling",
        ["Always", "Sometimes", "Rarely", "Never"],
        label_visibility="collapsed"
    )

    analyze = st.button("🔍 Analyze My Impact", use_container_width=True)

# ── Score Engine ──────────────────────────────────────────────────────────────
def compute_score(energy, water, transport, diet, recycling):
    score = 100

    # Energy (avg 350 kWh/mo)
    if energy < 150:    score += 15
    elif energy < 300:  score += 8
    elif energy > 600:  score -= 15
    elif energy > 900:  score -= 25

    # Water (avg 150 L/day)
    if water < 80:     score += 10
    elif water < 130:  score += 5
    elif water > 250:  score -= 10
    elif water > 400:  score -= 20

    # Transport
    t_scores = {
        "🚶 Walking / Cycling":       20,
        "🚌 Public Transit":           12,
        "⚡ Electric Vehicle":          8,
        "🚗 Personal Car (Petrol)":   -15,
        "✈️ Frequent Flying":          -30,
    }
    score += t_scores.get(transport, 0)

    # Diet
    d_scores = {"🌱 Vegan": 18, "🥦 Vegetarian": 12, "🐟 Pescatarian": 6,
                "🥩 Omnivore": -5, "🍖 Meat-Heavy": -18}
    score += d_scores.get(diet, 0)

    # Recycling
    r_scores = {"Always": 10, "Sometimes": 4, "Rarely": -5, "Never": -12}
    score += r_scores.get(recycling, 0)

    return max(0, min(100, score))

def score_label(s):
    if s >= 80: return "🌍 Eco Champion", "#22c55e"
    if s >= 60: return "🌱 Green Thinker", "#84cc16"
    if s >= 40: return "⚠️ Room to Grow",  "#eab308"
    return "🔴 High Footprint", "#ef4444"

score = compute_score(energy_kwh, water_liters, transport, diet, recycling)
label, color = score_label(score)

# ── CO2 Estimate ──────────────────────────────────────────────────────────────
t_co2 = {"🚶 Walking / Cycling": 0, "🚌 Public Transit": 40,
          "⚡ Electric Vehicle": 25, "🚗 Personal Car (Petrol)": 160,
          "✈️ Frequent Flying": 500}
d_co2 = {"🌱 Vegan": 50, "🥦 Vegetarian": 80, "🐟 Pescatarian": 120,
          "🥩 Omnivore": 180, "🍖 Meat-Heavy": 280}

monthly_co2 = round(
    (energy_kwh * 0.233) +
    (water_liters * 0.376) +
    t_co2.get(transport, 0) +
    d_co2.get(diet, 0)
)

# ── Metric Row ────────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="metric-grid">
  <div class="metric-card">
    <div class="metric-label">Sustainability Score</div>
    <div class="metric-value" style="color:{color}">{score}</div>
    <div class="metric-unit">{label}</div>
  </div>
  <div class="metric-card">
    <div class="metric-label">Monthly CO₂</div>
    <div class="metric-value">{monthly_co2}</div>
    <div class="metric-unit">kg CO₂ equivalent</div>
  </div>
  <div class="metric-card">
    <div class="metric-label">Energy Usage</div>
    <div class="metric-value">{energy_kwh}</div>
    <div class="metric-unit">kWh / month</div>
  </div>
  <div class="metric-card">
    <div class="metric-label">Water Usage</div>
    <div class="metric-value">{water_liters}</div>
    <div class="metric-unit">liters / day</div>
  </div>
</div>
""", unsafe_allow_html=True)

# ── Charts Row ────────────────────────────────────────────────────────────────
col1, col2 = st.columns([1, 1], gap="medium")

BG   = "#0b1f0f"
SURF = "#0f2914"
GRID = "#1a4020"
TEXT = "#8ab892"

with col1:
    st.markdown('<p class="section-header">// Carbon Footprint Breakdown</p>', unsafe_allow_html=True)

    categories = ["Energy", "Water", "Transport", "Diet"]
    values = [
        round(energy_kwh * 0.233),
        round(water_liters * 0.376),
        t_co2.get(transport, 0),
        d_co2.get(diet, 0),
    ]
    colors = ["#22c55e", "#06b6d4", "#eab308", "#84cc16"]

    fig_bar = go.Figure(go.Bar(
        x=categories, y=values,
        marker=dict(color=colors, line=dict(width=0)),
        hovertemplate="<b>%{x}</b><br>%{y} kg CO₂<extra></extra>",
    ))
    fig_bar.update_layout(
        paper_bgcolor=BG, plot_bgcolor=SURF,
        font=dict(family="Space Mono", color=TEXT, size=11),
        yaxis=dict(gridcolor=GRID, zerolinecolor=GRID, title="kg CO₂"),
        xaxis=dict(gridcolor=GRID),
        margin=dict(l=10, r=10, t=10, b=10),
        height=280,
        showlegend=False,
    )
    st.plotly_chart(fig_bar, use_container_width=True)

with col2:
    st.markdown('<p class="section-header">// Score Gauge</p>', unsafe_allow_html=True)

    fig_gauge = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score,
        domain={"x": [0, 1], "y": [0, 1]},
        number={"font": {"size": 42, "family": "Syne", "color": color}},
        gauge={
            "axis": {"range": [0, 100], "tickcolor": TEXT,
                     "tickfont": {"family": "Space Mono", "color": TEXT, "size": 10}},
            "bar":  {"color": color, "thickness": 0.25},
            "bgcolor": SURF,
            "borderwidth": 1,
            "bordercolor": GRID,
            "steps": [
                {"range": [0,  40], "color": "#1a0a0a"},
                {"range": [40, 60], "color": "#1a1a05"},
                {"range": [60, 80], "color": "#0d1f09"},
                {"range": [80,100], "color": "#0a2410"},
            ],
            "threshold": {"line": {"color": "#84cc16", "width": 3}, "value": score},
        }
    ))
    fig_gauge.update_layout(
        paper_bgcolor=BG,
        font=dict(family="Syne", color=TEXT),
        height=280,
        margin=dict(l=20, r=20, t=20, b=10),
    )
    st.plotly_chart(fig_gauge, use_container_width=True)

# ── Trend Line ────────────────────────────────────────────────────────────────
st.markdown('<p class="section-header">// Simulated Monthly CO₂ Trend</p>', unsafe_allow_html=True)

import random
random.seed(score)
months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
trend  = [monthly_co2 + random.randint(-60, 60) for _ in months]
trend[-1] = monthly_co2

fig_line = go.Figure()
fig_line.add_trace(go.Scatter(
    x=months, y=trend,
    mode="lines+markers",
    line=dict(color="#22c55e", width=2.5, shape="spline"),
    marker=dict(color="#84cc16", size=6),
    fill="tozeroy",
    fillcolor="rgba(34,197,94,0.07)",
    hovertemplate="%{x}: <b>%{y} kg CO₂</b><extra></extra>",
))
fig_line.update_layout(
    paper_bgcolor=BG, plot_bgcolor=SURF,
    font=dict(family="Space Mono", color=TEXT, size=11),
    yaxis=dict(gridcolor=GRID, zerolinecolor=GRID),
    xaxis=dict(gridcolor=GRID),
    margin=dict(l=10, r=10, t=10, b=10),
    height=220,
    showlegend=False,
)
st.plotly_chart(fig_line, use_container_width=True)

# ── AI Recommendations ────────────────────────────────────────────────────────
st.markdown('<p class="section-header">// AI Recommendations</p>', unsafe_allow_html=True)

if analyze or True:  # always show recs
    recs = []

    if energy_kwh > 400:
        recs.append(("⚡", "Energy", f"Your energy usage ({energy_kwh} kWh) is above average. Switch to LED lighting and smart plugs — could cut usage by 20–30%."))
    elif energy_kwh < 150:
        recs.append(("⚡", "Energy", "Excellent energy efficiency! Consider sharing your habits with your community or going solar to reach net-zero."))

    if water_liters > 200:
        recs.append(("💧", "Water", f"At {water_liters} L/day, water usage is high. Installing a low-flow showerhead saves ~50 L per shower."))
    elif water_liters < 80:
        recs.append(("💧", "Water", "Remarkable water conservation. Consider rainwater harvesting to reduce municipal demand further."))

    if "Car (Petrol)" in transport:
        recs.append(("🚗", "Transport", "Switching from petrol to an EV or public transit could reduce your transport emissions by up to 75%."))
    elif "Flying" in transport:
        recs.append(("✈️", "Transport", "Frequent flying is your largest impact driver. Offsetting with verified carbon credits can neutralize ~1 tonne per long-haul flight."))
    elif "Walking" in transport or "Cycling" in transport:
        recs.append(("🚴", "Transport", "Zero-emission commuting — you're already at the gold standard. Advocate for bike infrastructure in your city!"))

    if "Meat-Heavy" in diet:
        recs.append(("🍖", "Diet", "Meat-heavy diets generate ~280 kg CO₂/month from food alone. Even one meat-free day per week cuts ~15% of dietary emissions."))
    elif "Vegan" in diet:
        recs.append(("🌱", "Diet", "Plant-based diet delivers the lowest dietary footprint possible. Look into seasonal and locally sourced produce to go even further."))

    if recycling in ("Rarely", "Never"):
        recs.append(("♻️", "Recycling", "Consistent recycling diverts waste from landfills and reduces methane emissions. Start with paper, plastic, and glass separation."))

    if not recs:
        recs.append(("🌍", "Overall", "You're performing well across all categories! Focus on community engagement — sharing eco-habits multiplies your impact 10×."))

    for icon, tag, text in recs:
        st.markdown(f"""
        <div class="rec-card">
          <span class="rec-tag">{tag}</span><br>
          <span class="rec-icon">{icon}</span>
          <span class="rec-text">{text}</span>
        </div>
        """, unsafe_allow_html=True)

    # ── AI-powered deep rec (Anthropic API) ──────────────────────────────────
    st.markdown("---")
    st.markdown('<p class="section-header">// Deep AI Analysis</p>', unsafe_allow_html=True)

    if "ai_rec" not in st.session_state:
        st.session_state.ai_rec = None

    if st.button("✨ Generate Personalised AI Insight", use_container_width=True):
        with st.spinner("Consulting the model..."):
            try:
                payload = json.dumps({
                    "model": "claude-sonnet-4-20250514",
                    "max_tokens": 1000,
                    "messages": [{
                        "role": "user",
                        "content": (
                            f"You are EcoTrack AI, a friendly sustainability advisor. "
                            f"A user has the following profile:\n"
                            f"- Energy: {energy_kwh} kWh/month\n"
                            f"- Water: {water_liters} L/day\n"
                            f"- Transport: {transport}\n"
                            f"- Diet: {diet}\n"
                            f"- Recycling: {recycling}\n"
                            f"- Sustainability score: {score}/100 ({label})\n"
                            f"- Monthly CO₂ equivalent: {monthly_co2} kg\n\n"
                            f"Give a concise, personalised 3-paragraph insight: "
                            f"(1) what they're doing well, "
                            f"(2) their single biggest opportunity to reduce impact, "
                            f"(3) one inspiring fact or statistic to motivate them. "
                            f"Be warm, specific, and actionable. No bullet points."
                        )
                    }]
                }).encode()

                req = urllib.request.Request(
                    "https://api.anthropic.com/v1/messages",
                    data=payload,
                    headers={
                        "Content-Type": "application/json",
                        "anthropic-version": "2023-06-01",
                    },
                    method="POST"
                )
                with urllib.request.urlopen(req, timeout=30) as resp:
                    data = json.loads(resp.read())
                    st.session_state.ai_rec = data["content"][0]["text"]

            except urllib.error.HTTPError as e:
                body = e.read().decode()
                st.session_state.ai_rec = f"⚠️ API error {e.code}: {body[:200]}"
            except Exception as ex:
                st.session_state.ai_rec = f"⚠️ Could not reach AI: {ex}"

    if st.session_state.ai_rec:
        st.markdown(f"""
        <div class="rec-card" style="border-left-color: #06b6d4; background: #080f14;">
          <span class="rec-tag" style="background:rgba(6,182,212,0.12); color:#06b6d4;">AI · Personalised</span><br>
          <span class="rec-text">{st.session_state.ai_rec.replace(chr(10), '<br><br>')}</span>
        </div>
        """, unsafe_allow_html=True)

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="eco-footer">
  🌿 ECOTRACK AI &nbsp;·&nbsp; HACKATHON MVP &nbsp;·&nbsp; POWERED BY CLAUDE
</div>
""", unsafe_allow_html=True)
