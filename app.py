import streamlit as st

st.set_page_config(
    page_title="MIS Student HQ",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# MIS-INSPIRED VISUAL THEME
# =========================================================
st.markdown("""
<style>
:root {
    --navy: #102A43;
    --navy-2: #173F5F;
    --gold: #D4AF37;
    --gold-light: #F4D878;
    --maroon: #7A1F2B;
    --cream: #F8F7F3;
    --white: #FFFFFF;
    --text: #17212B;
    --muted: #667085;
}

@keyframes fadeInUp {
    from { opacity: 0; transform: translateY(18px); }
    to   { opacity: 1; transform: translateY(0); }
}
@keyframes fadeIn {
    from { opacity: 0; }
    to   { opacity: 1; }
}
@keyframes floatY {
    0%, 100% { transform: translateY(0); }
    50%      { transform: translateY(-6px); }
}
@keyframes pulseGlow {
    0%, 100% { box-shadow: 0 0 0 0 rgba(212,175,55,.45); }
    50%      { box-shadow: 0 0 0 8px rgba(212,175,55,0); }
}
@keyframes shimmer {
    0%   { background-position: -400px 0; }
    100% { background-position: 400px 0; }
}
@keyframes popIn {
    0%   { opacity: 0; transform: scale(.85); }
    70%  { opacity: 1; transform: scale(1.04); }
    100% { opacity: 1; transform: scale(1); }
}
@keyframes growWidth {
    from { width: 0%; }
}
@keyframes spinSlow {
    from { transform: rotate(0deg); }
    to   { transform: rotate(360deg); }
}

.stApp {
    background:
        radial-gradient(circle at 10% 0%, rgba(212,175,55,.14), transparent 28%),
        radial-gradient(circle at 90% 10%, rgba(122,31,43,.10), transparent 30%),
        linear-gradient(135deg, #F8F7F3 0%, #F2F5F8 100%);
    color: var(--text);
}

[data-testid="stHeader"] {
    background: rgba(248,247,243,.78);
}

.block-container {
    max-width: 1050px;
    padding-top: 2.5rem;
    padding-bottom: 3rem;
}

h1, h2, h3 {
    color: var(--navy) !important;
    font-weight: 800 !important;
    letter-spacing: -.02em;
    animation: fadeInUp .5s ease both;
}

p, label, .stMarkdown, [data-testid="stMetricLabel"] {
    color: var(--text);
}

.mis-hero {
    background: linear-gradient(135deg, var(--navy), var(--navy-2));
    color: white;
    padding: 30px 32px;
    border-radius: 24px;
    border: 1px solid rgba(212,175,55,.55);
    box-shadow: 0 16px 35px rgba(16,42,67,.18);
    margin-bottom: 25px;
    position: relative;
    overflow: hidden;
    animation: fadeInUp .6s ease both;
}

.mis-hero:after {
    content: "";
    position: absolute;
    width: 180px;
    height: 180px;
    right: -55px;
    top: -70px;
    border-radius: 50%;
    background: rgba(212,175,55,.18);
    animation: floatY 6s ease-in-out infinite;
}

.mis-hero .accent {
    color: var(--gold-light);
    font-weight: 800;
}

.mis-card {
    background: rgba(255,255,255,.94);
    border: 1px solid rgba(16,42,67,.10);
    border-top: 4px solid var(--gold);
    border-radius: 20px;
    padding: 22px;
    box-shadow: 0 8px 25px rgba(16,42,67,.08);
    margin-bottom: 18px;
    animation: fadeInUp .5s ease both;
    transition: transform .2s ease, box-shadow .2s ease;
}

.mis-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 14px 30px rgba(16,42,67,.14);
}

.mis-card-navy {
    border-top-color: var(--navy);
}

.mis-card-maroon {
    border-top-color: var(--maroon);
}

.mis-display {
    background: linear-gradient(135deg, #0B1F33, #173F5F);
    color: white;
    padding: 22px 24px;
    border-radius: 20px;
    border: 2px solid rgba(212,175,55,.65);
    box-shadow: 0 12px 30px rgba(16,42,67,.20);
    text-align: right;
    font-size: 42px;
    font-weight: 700;
    margin-bottom: 18px;
    overflow-x: auto;
    white-space: nowrap;
    animation: fadeIn .4s ease both;
    transition: box-shadow .2s ease;
}

.mis-section {
    background: rgba(255,255,255,.80);
    border-radius: 18px;
    padding: 18px 20px;
    margin: 18px 0;
    border-left: 5px solid var(--maroon);
    box-shadow: 0 5px 18px rgba(16,42,67,.06);
    animation: fadeInUp .5s ease both;
}

div.stButton > button {
    border-radius: 13px;
    border: 1px solid rgba(16,42,67,.14);
    background: white;
    color: var(--navy);
    font-weight: 700;
    min-height: 46px;
    transition: all .18s ease;
    box-shadow: 0 3px 10px rgba(16,42,67,.06);
}

div.stButton > button:hover {
    border-color: var(--gold);
    color: var(--navy);
    transform: translateY(-1px) scale(1.02);
    box-shadow: 0 7px 18px rgba(16,42,67,.12);
}

div.stButton > button:active {
    transform: translateY(0) scale(.97);
    transition: all .08s ease;
}

div.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, var(--maroon), #982A38);
    color: white;
    border: none;
}

div.stButton > button[kind="primary"]:hover {
    color: white;
    box-shadow: 0 8px 20px rgba(122,31,43,.25);
}

.stTextInput input,
.stNumberInput input,
.stTextArea textarea,
.stSelectbox div[data-baseweb="select"] > div {
    border-radius: 12px !important;
    border-color: rgba(16,42,67,.16) !important;
    background: white !important;
    transition: border-color .2s ease, box-shadow .2s ease;
}

.stTextInput input:focus,
.stNumberInput input:focus,
.stTextArea textarea:focus {
    border-color: var(--gold) !important;
    box-shadow: 0 0 0 2px rgba(212,175,55,.16) !important;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #102A43 0%, #173F5F 100%);
}

[data-testid="stSidebar"] * {
    color: white !important;
}

[data-testid="stSidebar"] .stTextInput input,
[data-testid="stSidebar"] .stTextArea textarea,
[data-testid="stSidebar"] .stSelectbox div[data-baseweb="select"] > div {
    color: var(--text) !important;
    background: white !important;
}

[data-testid="stSidebar"] div.stButton > button {
    background: var(--gold);
    color: var(--navy);
    border: none;
}

[data-testid="stSidebar"] div.stButton > button:hover {
    background: var(--gold-light);
    color: var(--navy);
}

[data-testid="stMetric"] {
    background: white;
    border: 1px solid rgba(16,42,67,.10);
    border-radius: 18px;
    padding: 18px;
    box-shadow: 0 6px 18px rgba(16,42,67,.07);
    animation: popIn .5s ease both;
    transition: transform .2s ease;
}

[data-testid="stMetric"]:hover {
    transform: translateY(-3px);
}

[data-testid="stMetricValue"] {
    color: var(--navy);
    font-weight: 800;
}

[data-testid="stDataFrame"] {
    border-radius: 16px;
    overflow: hidden;
    box-shadow: 0 6px 18px rgba(16,42,67,.07);
    animation: fadeIn .5s ease both;
}

div[data-testid="stAlert"] {
    border-radius: 14px;
    animation: fadeInUp .35s ease both;
}

hr {
    border-color: rgba(16,42,67,.10);
}

.mis-footer {
    text-align: center;
    color: var(--muted);
    padding: 25px 0 5px;
    font-size: 14px;
    animation: fadeIn .6s ease both;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<style>
.hq-title {
    font-size: clamp(38px, 5vw, 64px);
    line-height: 1;
    font-weight: 900;
    color: white;
    letter-spacing: -0.045em;
    animation: fadeInUp .6s ease both;
}
.hq-subtitle {
    color: rgba(255,255,255,.78);
    font-size: 17px;
    margin-top: 10px;
    animation: fadeInUp .7s ease both;
}
.hq-chip {
    display: inline-block;
    padding: 7px 12px;
    border-radius: 999px;
    background: rgba(212,175,55,.16);
    border: 1px solid rgba(212,175,55,.45);
    color: #F4D878;
    font-weight: 800;
    font-size: 12px;
    letter-spacing: .08em;
    text-transform: uppercase;
    animation: fadeIn .5s ease both, pulseGlow 2.8s ease-in-out infinite;
}
.hq-stat {
    background: rgba(255,255,255,.96);
    border-radius: 20px;
    padding: 20px;
    border: 1px solid rgba(16,42,67,.09);
    box-shadow: 0 8px 25px rgba(16,42,67,.08);
    min-height: 128px;
    animation: fadeInUp .55s ease both;
    transition: transform .2s ease, box-shadow .2s ease;
}
.hq-stat:hover {
    transform: translateY(-5px);
    box-shadow: 0 14px 28px rgba(16,42,67,.15);
}
.hq-stat-label {
    color: #667085;
    font-size: 13px;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: .08em;
}
.hq-stat-value {
    color: #102A43;
    font-size: 32px;
    font-weight: 900;
    margin-top: 8px;
    animation: popIn .5s ease both;
}
.hq-stat-small {
    color: #7A1F2B;
    font-size: 13px;
    font-weight: 700;
}
.hq-mission {
    background: linear-gradient(135deg, #102A43, #173F5F);
    color: white;
    border-radius: 22px;
    padding: 24px;
    border-left: 5px solid #D4AF37;
    box-shadow: 0 12px 30px rgba(16,42,67,.16);
    animation: fadeInUp .6s ease both;
    transition: transform .2s ease;
}
.hq-mission:hover {
    transform: translateY(-3px);
}
.hq-mission-title {
    color: #F4D878;
    font-size: 13px;
    text-transform: uppercase;
    letter-spacing: .12em;
    font-weight: 900;
}
.hq-mission-text {
    font-size: 25px;
    font-weight: 850;
    margin-top: 8px;
    animation: fadeIn .7s ease both;
}
.hq-progress {
    height: 11px;
    background: rgba(255,255,255,.18);
    border-radius: 99px;
    overflow: hidden;
    margin-top: 18px;
}
.hq-progress > div {
    height: 100%;
    background: linear-gradient(90deg, #D4AF37, #F4D878);
    background-size: 200% 100%;
    border-radius: 99px;
    animation: growWidth 1s ease-out both, shimmer 2.5s linear infinite;
    transition: width .6s ease;
}
.hq-universe {
    background: rgba(255,255,255,.90);
    border-radius: 22px;
    padding: 22px;
    border: 1px solid rgba(16,42,67,.09);
    box-shadow: 0 8px 25px rgba(16,42,67,.07);
    animation: fadeInUp .65s ease both;
}
.hq-planet {
    text-align: center;
    padding: 17px 8px;
    border-radius: 18px;
    background: linear-gradient(145deg, #F8F7F3, #FFFFFF);
    border: 1px solid rgba(16,42,67,.09);
    animation: popIn .5s ease both;
    transition: transform .25s ease, box-shadow .25s ease;
}
.hq-planet:hover {
    transform: translateY(-6px) scale(1.03);
    box-shadow: 0 12px 24px rgba(16,42,67,.12);
}
.hq-planet-icon {
    font-size: 34px;
    display: inline-block;
    animation: floatY 4s ease-in-out infinite;
}
.hq-planet-name {
    font-weight: 850;
    color: #102A43;
    margin-top: 5px;
}
.hq-planet-score {
    color: #7A1F2B;
    font-weight: 800;
    font-size: 13px;
}
.hq-level {
    background: linear-gradient(135deg, #7A1F2B, #982A38);
    border-radius: 22px;
    padding: 24px;
    color: white;
    box-shadow: 0 12px 30px rgba(122,31,43,.16);
    animation: fadeInUp .6s ease both;
    transition: transform .2s ease;
}
.hq-level:hover {
    transform: translateY(-3px);
}
.hq-level-name {
    color: #F4D878;
    font-size: 28px;
    font-weight: 900;
    animation: popIn .55s ease both;
}
.hq-xp {
    font-size: 14px;
    color: rgba(255,255,255,.82);
    margin-top: 4px;
}
.hq-footer {
    text-align: center;
    color: #667085;
    padding: 20px 0 10px;
    font-size: 13px;
    animation: fadeIn .7s ease both;
}
</style>
""", unsafe_allow_html=True)


# =========================================================
# 🎓 MIS STUDENT HQ — COMMAND CENTER
# =========================================================

if "student_name" not in st.session_state:
    st.session_state.student_name = "Student"

if "hq_xp" not in st.session_state:
    st.session_state.hq_xp = 0

if "hq_streak" not in st.session_state:
    st.session_state.hq_streak = 1

if "subjects" not in st.session_state:
    st.session_state.subjects = []

if "questions" not in st.session_state:
    st.session_state.questions = []

if "score" not in st.session_state:
    st.session_state.score = 0

if "flappy_xp" not in st.session_state:
    st.session_state.flappy_xp = 0

if "flappy_high_score" not in st.session_state:
    st.session_state.flappy_high_score = 0

if "flappy_last_nonce" not in st.session_state:
    st.session_state.flappy_last_nonce = ""

# -----------------------------------------------------------
# Catch XP reported back from the Flappy Bird panel.
# The game runs client-side inside an embedded iframe; when a
# round ends it redirects the top-level page carrying the
# pipes passed (= XP earned) plus a one-time nonce, so we
# never double-count the same round on a later rerun.
# -----------------------------------------------------------
qp = st.query_params
if "flappy_pipes" in qp:
    try:
        pipes_gained = int(qp.get("flappy_pipes", "0"))
    except (TypeError, ValueError):
        pipes_gained = 0

    nonce = qp.get("flappy_nonce", "")

    if pipes_gained > 0 and nonce and nonce != st.session_state.flappy_last_nonce:
        st.session_state.flappy_xp += pipes_gained
        st.session_state.flappy_last_nonce = nonce

    try:
        high = int(qp.get("flappy_high", "0"))
        st.session_state.flappy_high_score = max(
            st.session_state.flappy_high_score, high
        )
    except (TypeError, ValueError):
        pass

    st.query_params.clear()

subjects_for_hq = st.session_state.subjects
questions_for_hq = st.session_state.questions

hq_subject_count = len(subjects_for_hq)
hq_quiz_count = len(questions_for_hq)

if subjects_for_hq:
    hq_gpa = sum(s["GPA"] * s["Credits"] for s in subjects_for_hq) / sum(
        s["Credits"] for s in subjects_for_hq
    )
else:
    hq_gpa = 0.0

if hq_quiz_count:
    hq_quiz_percent = round((st.session_state.score / hq_quiz_count) * 100)
else:
    hq_quiz_percent = 0

# XP is based on what the student has actually added/completed.
# Every pipe cleared in Flappy Bird is worth 1 XP.
hq_dynamic_xp = (
    hq_subject_count * 20
    + hq_quiz_count * 10
    + st.session_state.score * 25
    + st.session_state.flappy_xp
)

hq_level = max(1, 1 + hq_dynamic_xp // 250)
hq_xp_in_level = hq_dynamic_xp % 250
hq_xp_percent = min(100, int((hq_xp_in_level / 250) * 100))

if hq_dynamic_xp >= 1000:
    hq_rank = "🎓 ACADEMIC MASTER"
elif hq_dynamic_xp >= 600:
    hq_rank = "🏆 ACHIEVER"
elif hq_dynamic_xp >= 300:
    hq_rank = "📚 SCHOLAR"
elif hq_dynamic_xp >= 100:
    hq_rank = "🧠 LEARNER"
else:
    hq_rank = "🌱 ROOKIE"

display_name = st.session_state.student_name

st.markdown(
    f"""
    <div class="mis-hero" style="padding:34px 36px;">
        <div class="hq-chip">MIS STUDENT HQ • COMMAND CENTER</div>
        <div class="hq-title" style="margin-top:14px;">Welcome back, {display_name}. 👋</div>
        <div class="hq-subtitle">
            Your academic universe is online. Track your progress, challenge yourself,
            and keep leveling up.
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.markdown(
        f"""
        <div class="hq-stat" style="animation-delay:.05s;">
            <div class="hq-stat-label">🎓 GPA</div>
            <div class="hq-stat-value">{hq_gpa:.2f}</div>
            <div class="hq-stat-small">{hq_subject_count} subject(s)</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with c2:
    st.markdown(
        f"""
        <div class="hq-stat" style="animation-delay:.15s;">
            <div class="hq-stat-label">⚡ XP</div>
            <div class="hq-stat-value">{hq_dynamic_xp}</div>
            <div class="hq-stat-small">Level {hq_level}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with c3:
    st.markdown(
        f"""
        <div class="hq-stat" style="animation-delay:.25s;">
            <div class="hq-stat-label">🧠 QUIZ SCORE</div>
            <div class="hq-stat-value">{hq_quiz_percent}%</div>
            <div class="hq-stat-small">{hq_quiz_count} question(s)</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with c4:
    st.markdown(
        f"""
        <div class="hq-stat" style="animation-delay:.35s;">
            <div class="hq-stat-label">🔥 STREAK</div>
            <div class="hq-stat-value">{st.session_state.hq_streak}</div>
            <div class="hq-stat-small">day(s) active</div>
        </div>
        """,
        unsafe_allow_html=True
    )

st.markdown("<div style='height:18px'></div>", unsafe_allow_html=True)

# =========================================================
# Main dashboard (left) + 🐦 Flappy Bird XP panel (right)
# =========================================================
dash_col, flappy_col = st.columns([2.1, 1])

with dash_col:

    left, right = st.columns([1.35, 1])

    with left:
        if hq_subject_count == 0:
            mission = "Create your first academic subject."
            mission_progress = 15
        elif hq_quiz_count == 0:
            mission = "Enter Quiz Master and create your first quiz."
            mission_progress = 40
        elif hq_quiz_percent < 80:
            mission = "Beat your current quiz score."
            mission_progress = max(45, hq_quiz_percent)
        else:
            mission = "You're on fire. Push your GPA even higher."
            mission_progress = min(100, int(hq_gpa / 4 * 100))

        st.markdown(
            f"""
            <div class="hq-mission">
                <div class="hq-mission-title">🎯 Today's Mission</div>
                <div class="hq-mission-text">{mission}</div>
                <div class="hq-progress"><div style="width:{mission_progress}%"></div></div>
                <div style="margin-top:9px;color:rgba(255,255,255,.70);font-size:13px;">
                    Mission progress • {mission_progress}%
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with right:
        st.markdown(
            f"""
            <div class="hq-level">
                <div style="font-size:12px;letter-spacing:.12em;font-weight:900;">
                    CURRENT RANK
                </div>
                <div class="hq-level-name">{hq_rank}</div>
                <div class="hq-xp">Level {hq_level} • {hq_xp_in_level}/250 XP</div>
                <div class="hq-progress">
                    <div style="width:{hq_xp_percent}%"></div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)

    st.markdown(
        """
        <div class="hq-universe">
            <div style="font-size:13px;font-weight:900;letter-spacing:.1em;color:#7A1F2B;">
                🌌 ACADEMIC UNIVERSE
            </div>
            <div style="font-size:27px;font-weight:900;color:#102A43;margin-top:4px;">
                Your subjects are your planets.
            </div>
            <div style="color:#667085;margin-bottom:16px;">
                Add subjects in GradeMaster and watch your academic universe grow.
            </div>
        """,
        unsafe_allow_html=True
    )

    if subjects_for_hq:
        planet_cols = st.columns(min(4, len(subjects_for_hq)))
        for index, subject_data in enumerate(subjects_for_hq):
            with planet_cols[index % len(planet_cols)]:
                mark = subject_data["Mark"]
                icon = "🌟" if mark >= 90 else "🪐" if mark >= 75 else "🌍"
                st.markdown(
                    f"""
                    <div class="hq-planet" style="animation-delay:{.05 * index}s;">
                        <div class="hq-planet-icon">{icon}</div>
                        <div class="hq-planet-name">{subject_data["Subject"]}</div>
                        <div class="hq-planet-score">
                            {subject_data["Mark"]:.0f}% • {subject_data["Letter"]}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
    else:
        empty_cols = st.columns(3)
        for col, content in zip(
            empty_cols,
            [("🪐", "Mathematics"), ("🌎", "Science"), ("📚", "English")]
        ):
            with col:
                st.markdown(
                    f"""
                    <div class="hq-planet" style="opacity:.65;">
                        <div class="hq-planet-icon">{content[0]}</div>
                        <div class="hq-planet-name">{content[1]}</div>
                        <div class="hq-planet-score">Awaiting data...</div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

    st.markdown("</div>", unsafe_allow_html=True)

with flappy_col:
    st.markdown(
        f"""
        <div class="hq-universe" style="padding:16px 16px 10px 16px;">
            <div style="font-size:13px;font-weight:900;letter-spacing:.1em;color:#7A1F2B;">
                🐦 FLAPPY BIRD
            </div>
            <div style="font-size:20px;font-weight:900;color:#102A43;margin-top:2px;">
                +1 XP per pipe you clear
            </div>
            <div style="color:#667085;font-size:13px;margin-bottom:10px;">
                Flappy XP so far: <b>{st.session_state.flappy_xp}</b> •
                Best run: <b>{st.session_state.flappy_high_score}</b> pipes
            </div>
        """,
        unsafe_allow_html=True
    )

    import streamlit.components.v1 as components

    flappy_bird_html = """
<!DOCTYPE html>
<html>
<head>
<style>
  * { box-sizing: border-box; }
  html, body { margin:0; padding:0; background:transparent; overflow:visible; }
  #wrap { display:flex; flex-direction:column; align-items:center; font-family:sans-serif;
          width:100%; padding:4px 0 10px; }
  canvas { display:block; background:linear-gradient(#7EC0EE,#CFEAFB); border-radius:14px;
           border:1px solid rgba(16,42,67,.15); box-shadow:0 6px 18px rgba(16,42,67,.12);
           touch-action:manipulation; max-width:100%; }
  #hud { display:flex; justify-content:space-between; width:250px; max-width:100%;
         margin:0 0 8px 0; font-weight:800; color:#102A43; font-size:13px; }
  #msg { width:250px; max-width:100%; min-height:20px; margin-top:8px; text-align:center;
         font-weight:900; color:#7A1F2B; font-size:13px; pointer-events:none; }
</style>
</head>
<body>
<div id="wrap">
  <div id="hud"><span>Pipes: <span id="score">0</span></span><span>Round XP: <span id="xp">0</span></span></div>
  <canvas id="game" width="250" height="330"></canvas>
  <div id="msg"></div>
</div>
<script>
const canvas = document.getElementById('game');
const ctx = canvas.getContext('2d');
const scoreEl = document.getElementById('score');
const xpEl = document.getElementById('xp');
const msgEl = document.getElementById('msg');

let bird, pipes, frame, score, gravity, gameOver, started;

function reset() {
  bird = { x: 55, y: 150, r: 11, vy: 0 };
  pipes = [];
  frame = 0;
  score = 0;
  gravity = 0.45;
  gameOver = false;
  started = false;
  scoreEl.textContent = "0";
  xpEl.textContent = "0";
  msgEl.textContent = "Click / tap / space to start";
}
reset();

function flap() {
  if (gameOver) { reset(); return; }
  started = true;
  bird.vy = -7.2;
}

canvas.addEventListener('mousedown', flap);
canvas.addEventListener('touchstart', function(e){ e.preventDefault(); flap(); }, {passive:false});
document.addEventListener('keydown', function(e){
  if (e.code === 'Space') { e.preventDefault(); flap(); }
});

const gapHeight = 108;
const pipeWidth = 42;
const pipeSpeed = 2.1;

function spawnPipe() {
  const margin = 40;
  const top = margin + Math.random() * (canvas.height - gapHeight - margin * 2);
  pipes.push({ x: canvas.width, top: top, passed: false });
}

function sendXpToApp(pipesThisRound) {
  if (pipesThisRound <= 0) return;
  const nonce = Date.now().toString(36) + Math.random().toString(36).slice(2);
  try {
    const target = window.top;
    const url = new URL(target.location.href);
    url.searchParams.set('flappy_pipes', pipesThisRound);
    url.searchParams.set('flappy_nonce', nonce);
    url.searchParams.set('flappy_high', pipesThisRound);
    target.location.href = url.toString();
  } catch (e) {
    // cross-origin fallback: XP stays visible in-panel only
  }
}

function loop() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);

  if (started && !gameOver) {
    bird.vy += gravity;
    bird.y += bird.vy;

    frame++;
    if (frame % 95 === 0) spawnPipe();

    for (const p of pipes) {
      p.x -= pipeSpeed;

      if (!p.passed && p.x + pipeWidth < bird.x) {
        p.passed = true;
        score++;
        scoreEl.textContent = score;
        xpEl.textContent = score;
      }

      if (
        bird.x + bird.r > p.x && bird.x - bird.r < p.x + pipeWidth &&
        (bird.y - bird.r < p.top || bird.y + bird.r > p.top + gapHeight)
      ) {
        gameOver = true;
      }
    }

    pipes = pipes.filter(p => p.x + pipeWidth > -5);

    if (bird.y + bird.r > canvas.height || bird.y - bird.r < 0) {
      gameOver = true;
    }

    if (gameOver) {
      msgEl.textContent = "Crashed! +" + score + " XP saved. Click to retry.";
      sendXpToApp(score);
    }
  }

  ctx.fillStyle = "#2E8B57";
  for (const p of pipes) {
    ctx.fillRect(p.x, 0, pipeWidth, p.top);
    ctx.fillRect(p.x, p.top + gapHeight, pipeWidth, canvas.height - p.top - gapHeight);
  }

  ctx.fillStyle = "#D4AF37";
  ctx.beginPath();
  ctx.arc(bird.x, bird.y, bird.r, 0, Math.PI * 2);
  ctx.fill();
  ctx.strokeStyle = "#102A43";
  ctx.lineWidth = 2;
  ctx.stroke();

  requestAnimationFrame(loop);
}
loop();
</script>
</body>
</html>
"""

    components.html(flappy_bird_html, height=430, scrolling=False)

    st.markdown("</div>", unsafe_allow_html=True)

st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)

st.markdown(
    """
    <div class="hq-footer">
        🎓 MIS Student HQ • Learn • Track • Challenge • Level Up
    </div>
    """,
    unsafe_allow_html=True
)

st.divider()


# Title
st.markdown('<div class="mis-hero"><div style="font-size:38px;font-weight:800;">👤 My Profile</div><div style="font-size:17px;margin-top:6px;">Welcome to your <span class="accent">personal profile</span></div></div>', unsafe_allow_html=True)
st.write("Fill in your information below!")

name = st.text_input("What is your name?")
age = st.number_input("How old are you?", min_value=1, max_value=100, step=1)
school = st.text_input("What school do you go to?")
subject = st.text_input("What is your favorite subject?")
hobby = st.text_input("What is your favorite hobby?")

if st.button("✨ Create My Profile"):
    if name and school and subject and hobby:
        st.session_state.student_name = name
        st.session_state.hq_streak = max(st.session_state.hq_streak, 2)
        st.success("Profile created!")

        st.subheader(f"Hello! My name is {name}.")
        st.write(f"🎂 I am {age} years old.")
        st.write(f"🏫 I go to {school}.")
        st.write(f"📚 My favorite subject is {subject}.")
        st.write(f"🎮 I enjoy {hobby}.")

    else:
        st.warning("Please fill in all the fields!")

# -------------------------
# MEMORY
# -------------------------

if "expression" not in st.session_state:
    st.session_state.expression = ""

if "display" not in st.session_state:
    st.session_state.display = "0"


def add_number(number):
    st.session_state.expression = (
        st.session_state.expression + str(number)
    )
    st.session_state.display = st.session_state.expression


def add_operator(operator):
    if st.session_state.expression == "":
        return
    last = st.session_state.expression[-1]
    if last in "+-×÷":
        return
    st.session_state.expression = (
        st.session_state.expression + operator
    )
    st.session_state.display = st.session_state.expression


def calculate():
    if st.session_state.expression == "":
        return
    expression = st.session_state.expression
    if expression[-1] in "+-×÷":
        return
    expression = expression.replace("×", "*")
    expression = expression.replace("÷", "/")
    try:
        result = eval(expression)
        if result == int(result):
            result = int(result)
        st.session_state.display = str(result)
        st.session_state.expression = str(result)
    except ZeroDivisionError:
        st.session_state.display = "Error"
        st.session_state.expression = ""
    except:
        st.session_state.display = "Error"
        st.session_state.expression = ""


def clear():
    st.session_state.expression = ""
    st.session_state.display = "0"


st.markdown('<div class="mis-hero"><div style="font-size:38px;font-weight:800;">🧮 Calculator</div><div style="font-size:17px;margin-top:6px;">Simple, clean, and <span class="accent">powerful</span></div></div>', unsafe_allow_html=True)

st.markdown(
    "<div class='mis-display' style='"
    "background:linear-gradient(135deg,#0B1F33,#173F5F);"
    "color:white;"
    "padding:22px 24px;"
    "border-radius:20px;"
    "text-align:right;"
    "font-size:40px;"
    "margin-bottom:15px;"
    "overflow-x:auto;"
    "white-space:nowrap;"
    "'>"
    + st.session_state.display
    + "</div>",
    unsafe_allow_html=True
)

col1, col2, col3, col4 = st.columns(4)
with col1:
    if st.button("AC", use_container_width=True):
        clear()
        st.rerun()
with col2:
    if st.button("÷", use_container_width=True):
        add_operator("÷")
        st.rerun()
with col3:
    if st.button("×", use_container_width=True):
        add_operator("×")
        st.rerun()
with col4:
    if st.button("-", use_container_width=True):
        add_operator("-")
        st.rerun()

col1, col2, col3, col4 = st.columns(4)
with col1:
    if st.button("7", use_container_width=True):
        add_number(7)
        st.rerun()
with col2:
    if st.button("8", use_container_width=True):
        add_number(8)
        st.rerun()
with col3:
    if st.button("9", use_container_width=True):
        add_number(9)
        st.rerun()
with col4:
    if st.button("+", use_container_width=True):
        add_operator("+")
        st.rerun()

col1, col2, col3, col4 = st.columns(4)
with col1:
    if st.button("4", use_container_width=True):
        add_number(4)
        st.rerun()
with col2:
    if st.button("5", use_container_width=True):
        add_number(5)
        st.rerun()
with col3:
    if st.button("6", use_container_width=True):
        add_number(6)
        st.rerun()
with col4:
    if st.button("=", use_container_width=True):
        calculate()
        st.rerun()

col1, col2, col3, col4 = st.columns(4)
with col1:
    if st.button("1", use_container_width=True):
        add_number(1)
        st.rerun()
with col2:
    if st.button("2", use_container_width=True):
        add_number(2)
        st.rerun()
with col3:
    if st.button("3", use_container_width=True):
        add_number(3)
        st.rerun()
with col4:
    if st.button("0", use_container_width=True):
        add_number(0)
        st.rerun()

import pandas as pd

st.markdown("""
<style>
    .main { background-color: #f5f7fb; }
    .title { font-size: 45px; font-weight: 800; margin-bottom: 0px; animation: fadeInUp .5s ease both; }
    .subtitle { color: #6b7280; font-size: 18px; margin-bottom: 30px; animation: fadeInUp .6s ease both; }
    .card { background-color: white; padding: 25px; border-radius: 18px; box-shadow: 0px 4px 15px rgba(0,0,0,0.06); margin-bottom: 20px; animation: fadeInUp .5s ease both; transition: transform .2s ease; }
    .card:hover { transform: translateY(-4px); }
    .gpa { font-size: 55px; font-weight: 800; animation: popIn .5s ease both; }
    .grade { font-size: 28px; font-weight: 700; animation: popIn .5s ease both; }
</style>
""", unsafe_allow_html=True)


def get_grade(mark):
    if mark >= 90:
        return "A", 4.0
    elif mark >= 80:
        return "B", 3.0
    elif mark >= 70:
        return "C", 2.0
    elif mark >= 60:
        return "D", 1.0
    else:
        return "F", 0.0


st.markdown(
    '<div class="mis-hero"><div style="font-size:38px;font-weight:800;">🎓 GradeMaster</div><div style="font-size:17px;">Your personal <span class="accent">GPA & Grade Calculator</span></div></div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your personal GPA & Grade Calculator</div>',
    unsafe_allow_html=True
)

st.markdown("### 📚 Add Your Subjects")

with st.container():
    col1, col2, col3 = st.columns([2, 1, 1])
    with col1:
        subject_name = st.text_input("Subject Name", placeholder="e.g. Mathematics")
    with col2:
        mark = st.number_input("Mark", min_value=0.0, max_value=100.0, value=80.0, step=1.0)
    with col3:
        credit = st.number_input("Credits", min_value=1.0, max_value=10.0, value=1.0, step=1.0)

    if st.button("➕ Add Subject", use_container_width=True):
        if subject_name.strip() == "":
            st.warning("Please enter a subject name.")
        else:
            letter, gpa = get_grade(mark)
            st.session_state.subjects.append({
                "Subject": subject_name,
                "Mark": mark,
                "Letter": letter,
                "GPA": gpa,
                "Credits": credit
            })
            st.success(f"{subject_name} added successfully!")

if len(st.session_state.subjects) > 0:
    st.markdown("### 📋 Your Subjects")
    df = pd.DataFrame(st.session_state.subjects)
    st.dataframe(df, use_container_width=True, hide_index=True)

    total_points = 0
    total_credits = 0
    for subject in st.session_state.subjects:
        total_points += subject["GPA"] * subject["Credits"]
        total_credits += subject["Credits"]

    overall_gpa = total_points / total_credits

    if overall_gpa >= 3.5:
        overall_letter = "A"
    elif overall_gpa >= 2.5:
        overall_letter = "B"
    elif overall_gpa >= 1.5:
        overall_letter = "C"
    elif overall_gpa >= 0.5:
        overall_letter = "D"
    else:
        overall_letter = "F"

    st.markdown("### 🏆 Your Results")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(
            f"""<div class="mis-card"><div>Overall GPA</div><div class="gpa">{overall_gpa:.2f}</div><div>out of 4.00</div></div>""",
            unsafe_allow_html=True
        )
    with col2:
        st.markdown(
            f"""<div class="mis-card"><div>Overall Grade</div><div class="grade">{overall_letter}</div><div>Your overall letter grade</div></div>""",
            unsafe_allow_html=True
        )
    with col3:
        st.markdown(
            f"""<div class="mis-card"><div>Total Subjects</div><div class="gpa">{len(st.session_state.subjects)}</div><div>Subjects calculated</div></div>""",
            unsafe_allow_html=True
        )

    if overall_gpa >= 3.5:
        st.success("🌟 Excellent! You're performing extremely well!")
    elif overall_gpa >= 3.0:
        st.info("👏 Great job! Keep up the good work!")
    elif overall_gpa >= 2.0:
        st.warning("💪 You're doing okay. There's room to improve!")
    else:
        st.error("📖 Keep working! You can definitely improve your GPA.")

    st.markdown("### 🗑️ Manage Subjects")
    subject_to_delete = st.selectbox(
        "Choose a subject to remove",
        [s["Subject"] for s in st.session_state.subjects]
    )
    if st.button("🗑️ Remove Selected Subject"):
        st.session_state.subjects = [
            s for s in st.session_state.subjects
            if s["Subject"] != subject_to_delete
        ]
        st.rerun()
else:
    st.info("📚 Add your subjects above to start calculating your GPA!")

st.divider()

if st.button("🔄 Reset Everything", use_container_width=True):
    st.session_state.subjects = []
    st.rerun()

st.markdown("<center>🎓 GradeMaster • Built with Python & Streamlit</center>", unsafe_allow_html=True)

st.markdown("""
<style>
    .main-title { text-align: center; font-size: 45px; font-weight: bold; margin-bottom: 5px; animation: fadeInUp .5s ease both; }
    .subtitle { text-align: center; color: #777; font-size: 18px; margin-bottom: 30px; animation: fadeInUp .6s ease both; }
    .question-box { padding: 20px; border-radius: 15px; background-color: white; border: 1px solid rgba(16,42,67,.10); margin-bottom: 15px; animation: fadeInUp .4s ease both; transition: transform .2s ease; }
    .question-box:hover { transform: translateY(-3px); }
    .score-box { padding: 30px; border-radius: 20px; text-align: center; background-color: white; border: 1px solid rgba(16,42,67,.10); margin-top: 20px; animation: popIn .55s ease both; }
</style>
""", unsafe_allow_html=True)

if "quiz_started" not in st.session_state:
    st.session_state.quiz_started = False

if "quiz_finished" not in st.session_state:
    st.session_state.quiz_finished = False

st.markdown('<div class="mis-hero"><div style="font-size:38px;font-weight:800;">🧠 Quiz Master</div><div style="font-size:17px;">Create, play, and <span class="accent">test your knowledge</span></div></div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Create your own quiz and test your knowledge!</div>', unsafe_allow_html=True)

st.sidebar.title("⚙️ Quiz Creator")
st.sidebar.write("Add your questions below.")

question_text = st.sidebar.text_area("Question", placeholder="Example: What is the capital of Indonesia?")
answer_a = st.sidebar.text_input("Answer A", placeholder="Example: Jakarta")
answer_b = st.sidebar.text_input("Answer B", placeholder="Example: Bandung")
answer_c = st.sidebar.text_input("Answer C", placeholder="Example: Surabaya")
answer_d = st.sidebar.text_input("Answer D", placeholder="Example: Manado")
correct_answer = st.sidebar.selectbox("Correct Answer", ["A", "B", "C", "D"])

if st.sidebar.button("➕ Add Question", use_container_width=True):
    if not question_text:
        st.sidebar.error("Please enter a question.")
    elif not answer_a or not answer_b or not answer_c or not answer_d:
        st.sidebar.error("Please fill in all 4 answers.")
    else:
        new_question = {
            "question": question_text,
            "answers": {"A": answer_a, "B": answer_b, "C": answer_c, "D": answer_d},
            "correct": correct_answer
        }
        st.session_state.questions.append(new_question)
        st.sidebar.success("Question added!")
        st.rerun()

st.sidebar.divider()
st.sidebar.subheader("📚 Your Questions")

if len(st.session_state.questions) == 0:
    st.sidebar.info("No questions added yet.")
else:
    for i, q in enumerate(st.session_state.questions):
        st.sidebar.write(f"**{i + 1}.** {q['question']}")
        if st.sidebar.button(f"🗑️ Delete Question {i + 1}", key=f"delete_{i}", use_container_width=True):
            st.session_state.questions.pop(i)
            st.rerun()

if not st.session_state.quiz_started:
    st.header("📖 Quiz Setup")
    if len(st.session_state.questions) == 0:
        st.info("👈 Start by adding questions using the Quiz Creator in the sidebar.")
    else:
        st.success(f"You currently have **{len(st.session_state.questions)} questions**.")
        st.write("### Questions in your quiz")
        for i, q in enumerate(st.session_state.questions):
            with st.container(border=True):
                st.write(f"**Question {i + 1}:** {q['question']}")
                st.write(f"A. {q['answers']['A']}")
                st.write(f"B. {q['answers']['B']}")
                st.write(f"C. {q['answers']['C']}")
                st.write(f"D. {q['answers']['D']}")
        st.divider()
        if st.button("🚀 Start Quiz", use_container_width=True, type="primary"):
            st.session_state.quiz_started = True
            st.session_state.quiz_finished = False
            st.session_state.score = 0
            st.rerun()
else:
    st.header("📝 Take the Quiz")
    if not st.session_state.quiz_finished:
        st.write(f"Answer all **{len(st.session_state.questions)} questions**.")
        st.divider()
        answers = []
        for i, q in enumerate(st.session_state.questions):
            st.subheader(f"Question {i + 1}")
            st.write(f"**{q['question']}**")
            selected = st.radio(
                "Choose your answer:",
                [f"A. {q['answers']['A']}", f"B. {q['answers']['B']}", f"C. {q['answers']['C']}", f"D. {q['answers']['D']}"],
                key=f"question_{i}",
                index=None
            )
            answers.append(selected)
            st.divider()

        if st.button("✅ Submit Quiz", use_container_width=True, type="primary"):
            score = 0
            unanswered = 0
            for i, selected in enumerate(answers):
                if selected is None:
                    unanswered += 1
                    continue
                selected_letter = selected[0]
                if selected_letter == st.session_state.questions[i]["correct"]:
                    score += 1
            if unanswered > 0:
                st.warning(f"You still have {unanswered} unanswered question(s). Please answer all questions.")
            else:
                st.session_state.score = score
                st.session_state.quiz_finished = True
                st.rerun()
    else:
        total = len(st.session_state.questions)
        score = st.session_state.score
        percentage = (score / total) * 100

        st.markdown('<div class="score-box">', unsafe_allow_html=True)
        st.title("🎉 Quiz Complete!")
        st.metric("Your Score", f"{score} / {total}")
        st.metric("Percentage", f"{percentage:.1f}%")

        if percentage >= 90:
            st.success("🏆 Excellent! You really know your stuff!")
        elif percentage >= 75:
            st.success("👏 Great job! Keep it up!")
        elif percentage >= 50:
            st.warning("👍 Not bad! A little more practice will help.")
        else:
            st.error("📚 Keep practicing! You can improve!")

        st.markdown('</div>', unsafe_allow_html=True)
        st.divider()

        st.header("📋 Answer Review")
        for i, q in enumerate(st.session_state.questions):
            st.write(f"### Question {i + 1}")
            st.write(q["question"])
            correct_letter = q["correct"]
            correct_text = q["answers"][correct_letter]
            st.success(f"✅ Correct Answer: {correct_letter}. {correct_text}")

        st.divider()
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🔄 Retake Quiz", use_container_width=True):
                st.session_state.quiz_started = True
                st.session_state.quiz_finished = False
                st.session_state.score = 0
                st.rerun()
        with col2:
            if st.button("🏠 Back to Editor", use_container_width=True):
                st.session_state.quiz_started = False
                st.session_state.quiz_finished = False
                st.rerun()

st.sidebar.divider()
if st.sidebar.button("🧹 Reset Everything", use_container_width=True):
    st.session_state.questions = []
    st.session_state.quiz_started = False
    st.session_state.quiz_finished = False
    st.session_state.score = 0
    st.rerun()

st.markdown('<div class="mis-footer">Manado Independent School • Student Toolkit</div>', unsafe_allow_html=True)

# ==========================================
# 🎯 NUMBER QUEST - GUESS THE NUMBER
# ==========================================

import random as game_random

st.markdown("---")

st.markdown("""
<div class="mis-hero">
    <div style="font-size:38px;font-weight:800;">🎯 Number Quest</div>
    <div style="font-size:17px;">
        Guess the secret number and conquer every level!
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown(
    '<div class="subtitle">Think carefully, use your hints, and beat the game!</div>',
    unsafe_allow_html=True
)

# Difficulty levels
levels = {
    "🟢 Beginner": {"max": 10, "attempts": 5},
    "🔵 Easy": {"max": 50, "attempts": 7},
    "🟡 Medium": {"max": 100, "attempts": 8},
    "🟠 Hard": {"max": 500, "attempts": 10},
    "🔴 Extreme": {"max": 1000, "attempts": 12}
}

# Initialize game state
defaults = {
    "nq_active": False,
    "nq_target": 0,
    "nq_attempts": 0,
    "nq_max_attempts": 0,
    "nq_max_number": 10,
    "nq_feedback": "",
    "nq_won": False,
    "nq_level": "🟢 Beginner"
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# Level selection
st.subheader("⚙️ Select Your Difficulty")

selected_level = st.selectbox(
    "Choose your level:",
    list(levels.keys()),
    key="nq_level_select",
    disabled=st.session_state.nq_active
)

settings = levels[selected_level]

col1, col2 = st.columns(2)

with col1:
    st.metric("Number Range", f"1 - {settings['max']}")

with col2:
    st.metric("Attempts Allowed", settings["attempts"])

# Start game
if st.button(
    "🚀 Start / Restart Game",
    use_container_width=True,
    type="primary",
    key="nq_start"
):
    st.session_state.nq_target = game_random.randint(
        1, settings["max"]
    )
    st.session_state.nq_attempts = 0
    st.session_state.nq_max_attempts = settings["attempts"]
    st.session_state.nq_max_number = settings["max"]
    st.session_state.nq_active = True
    st.session_state.nq_won = False
    st.session_state.nq_feedback = ""
    st.session_state.nq_level = selected_level
    st.rerun()

st.divider()

# Game section
if st.session_state.nq_active:

    st.markdown("### 🔍 Find the Secret Number!")

    st.info(
        f"I'm thinking of a number between **1 and "
        f"{st.session_state.nq_max_number}**. "
        "Can you guess it?"
    )

    remaining = (
        st.session_state.nq_max_attempts
        - st.session_state.nq_attempts
    )

    st.write(f"**❤️ Attempts remaining: {remaining}**")

    st.progress(
        st.session_state.nq_attempts
        / st.session_state.nq_max_attempts
    )

    with st.form("nq_guess_form", clear_on_submit=True):

        player_guess = st.number_input(
            "Enter your guess:",
            min_value=1,
            max_value=st.session_state.nq_max_number,
            step=1,
            key="nq_guess_input"
        )

        submit_guess = st.form_submit_button(
            "🎯 Submit Guess",
            use_container_width=True
        )

    if submit_guess:

        st.session_state.nq_attempts += 1

        if player_guess == st.session_state.nq_target:

            st.session_state.nq_won = True
            st.session_state.nq_active = False

            st.session_state.nq_feedback = (
                "🎉 Correct! You found the secret number!"
            )

        elif st.session_state.nq_attempts >= st.session_state.nq_max_attempts:

            st.session_state.nq_won = False
            st.session_state.nq_active = False

            st.session_state.nq_feedback = (
                f"Game Over! The secret number was "
                f"{st.session_state.nq_target}."
            )

        elif player_guess < st.session_state.nq_target:

            st.session_state.nq_feedback = (
                "⬆️ Too low! Try a higher number."
            )

        else:

            st.session_state.nq_feedback = (
                "⬇️ Too high! Try a lower number."
            )

        st.rerun()

    if st.session_state.nq_feedback:
        st.warning(st.session_state.nq_feedback)

# Results
if (
    not st.session_state.nq_active
    and st.session_state.nq_feedback
):

    if st.session_state.nq_won:

        st.balloons()

        st.success("🏆 VICTORY! You guessed the number!")

        st.metric(
            "Attempts Used",
            st.session_state.nq_attempts
        )

        st.write(
            f"Difficulty completed: **{st.session_state.nq_level}**"
        )

    else:

        st.error("Better luck next time! Keep practicing.")

    if st.button(
        "🔄 Play Again",
        use_container_width=True,
        key="nq_play_again"
    ):
        st.session_state.nq_active = False
        st.session_state.nq_feedback = ""
        st.session_state.nq_won = False
        st.rerun()

st.markdown(
    '<div class="mis-footer">Number Quest • Manado Independent School</div>',
    unsafe_allow_html=True
)
# ==========================================
# 📝 TO-DO LIST
# ==========================================

st.markdown("---")
st.markdown(
    '<div class="mis-hero"><div style="font-size:38px;font-weight:800;">📝 To-Do List</div><div style="font-size:17px;">Organize your tasks and stay productive.</div></div>',
    unsafe_allow_html=True
)

if "todo_tasks" not in st.session_state:
    st.session_state.todo_tasks = []

with st.form("todo_add_form", clear_on_submit=True):
    todo_text = st.text_input("Task", placeholder="What do you need to do?")
    todo_priority = st.selectbox("Priority", ["Low", "Medium", "High"])
    todo_due = st.date_input("Due date")
    todo_add = st.form_submit_button("➕ Add Task", use_container_width=True)

if todo_add:
    if todo_text.strip():
        st.session_state.todo_tasks.append({
            "Task": todo_text.strip(),
            "Priority": todo_priority,
            "Due Date": str(todo_due),
            "Done": False
        })
        st.rerun()
    else:
        st.warning("Please enter a task first.")

if st.session_state.todo_tasks:
    st.subheader("Your Tasks")

    for i, task in enumerate(st.session_state.todo_tasks):
        tcol1, tcol2 = st.columns([5, 1])

        with tcol1:
            old_status = task["Done"]

            completed = st.checkbox(
                f"{task['Task']} | {task['Priority']} Priority | Due {task['Due Date']}",
                value=old_status,
                key=f"todo_done_{i}"
            )

            st.session_state.todo_tasks[i]["Done"] = completed

            # Congratulate whenever a task changes from unfinished to finished
            if completed and not old_status:
                st.success(f"🎉 Congratulations! You completed: {task['Task']}!")

        with tcol2:
            if st.button("🗑️", key=f"todo_delete_{i}"):
                st.session_state.todo_tasks.pop(i)
                st.rerun()

    finished_tasks = sum(task["Done"] for task in st.session_state.todo_tasks)
    total_tasks = len(st.session_state.todo_tasks)

    st.progress(finished_tasks / total_tasks)
    st.caption(f"{finished_tasks} out of {total_tasks} tasks completed!")

    if finished_tasks == total_tasks:
        st.balloons()
        st.success("🏆 AMAZING! You completed ALL your tasks! Keep up the great work!")

    if st.button("🧹 Clear Completed Tasks", key="todo_clear_completed"):
        st.session_state.todo_tasks = [
            task for task in st.session_state.todo_tasks if not task["Done"]
        ]
        st.rerun()

else:
    st.info("No tasks yet. Add a task above!")


# ==========================================
# 💰 MONEY MANAGER
# ==========================================

st.markdown("---")
st.markdown(
    '<div class="mis-hero"><div style="font-size:38px;font-weight:800;">💰 Money Manager</div><div style="font-size:17px;">Track your allowance, expenses, and remaining balance.</div></div>',
    unsafe_allow_html=True
)

if "money_transactions" not in st.session_state:
    st.session_state.money_transactions = []

# Add transaction
with st.form("money_transaction_form", clear_on_submit=True):

    money_type = st.selectbox("Transaction Type", ["Allowance / Income", "Expense"])

    money_amount = st.number_input(
        "Amount (Rp)",
        min_value=0.0,
        step=1000.0
    )

    money_category = st.text_input(
        "Category",
        placeholder="e.g. Food, Transport, Allowance"
    )

    money_date = st.date_input("Transaction Date")
    money_note = st.text_input("Note (optional)")

    money_submit = st.form_submit_button(
        "➕ Add Transaction",
        use_container_width=True
    )

if money_submit:
    if money_amount > 0 and money_category.strip():

        st.session_state.money_transactions.append({
            "Date": str(money_date),
            "Type": money_type,
            "Category": money_category.strip(),
            "Amount (Rp)": money_amount,
            "Note": money_note.strip()
        })

        st.success("Transaction added successfully!")
        st.rerun()

    else:
        st.warning("Please enter an amount greater than zero and a category.")


# ==========================================
# 📊 MONEY SUMMARY
# ==========================================

if st.session_state.money_transactions:

    money_df = pd.DataFrame(st.session_state.money_transactions)

    total_allowance = money_df.loc[
        money_df["Type"] == "Allowance / Income",
        "Amount (Rp)"
    ].sum()

    total_expenses = money_df.loc[
        money_df["Type"] == "Expense",
        "Amount (Rp)"
    ].sum()

    remaining_balance = total_allowance - total_expenses

    st.subheader("📊 Financial Overview")

    money_col1, money_col2, money_col3 = st.columns(3)

    money_col1.metric(
        "💵 Total Allowance",
        f"Rp {total_allowance:,.0f}"
    )

    money_col2.metric(
        "🛒 Total Expenses",
        f"Rp {total_expenses:,.0f}"
    )

    money_col3.metric(
        "💰 Remaining Balance",
        f"Rp {remaining_balance:,.0f}"
    )


# ==========================================
# 📜 TRANSACTION HISTORY
# ==========================================

    st.subheader("📜 Transaction History")

    for i, transaction in enumerate(st.session_state.money_transactions):

        hcol1, hcol2 = st.columns([5, 1])

        with hcol1:
            if transaction["Type"] == "Expense":
                st.markdown(
                    f"🔴 **{transaction['Category']}** — "
                    f"Rp {transaction['Amount (Rp)']:,.0f}"
                )
            else:
                st.markdown(
                    f"🟢 **{transaction['Category']}** — "
                    f"Rp {transaction['Amount (Rp)']:,.0f}"
                )

            st.caption(
                f"📅 {transaction['Date']} | "
                f"{transaction['Type']} | "
                f"{transaction['Note'] if transaction['Note'] else 'No note'}"
            )

        with hcol2:
            if st.button("🗑️", key=f"money_delete_{i}"):
                st.session_state.money_transactions.pop(i)
                st.rerun()

    # Full transaction table
    st.subheader("📋 All Transactions")
    st.dataframe(
        money_df,
        use_container_width=True,
        hide_index=True
    )


# ==========================================
# 📥 EXPORT DIRECTLY TO MICROSOFT EXCEL
# ==========================================

from io import BytesIO

excel_buffer = BytesIO()

summary_df = pd.DataFrame({
    "Financial Summary": [
        "Total Allowance",
        "Total Expenses",
        "Remaining Balance"
    ],
    "Amount (Rp)": [
        total_allowance,
        total_expenses,
        remaining_balance
    ]
})

with pd.ExcelWriter(excel_buffer, engine="openpyxl") as writer:
    money_df.to_excel(
        writer,
        index=False,
        sheet_name="Transaction History"
    )

    summary_df.to_excel(
        writer,
        index=False,
        sheet_name="Financial Summary"
    )

excel_buffer.seek(0)

st.subheader("📥 Export to Microsoft Excel")

st.download_button(
    label="📊 Download & Open in Microsoft Excel (.xlsx)",
    data=excel_buffer.getvalue(),
    file_name="Money_Manager.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    use_container_width=True
)
