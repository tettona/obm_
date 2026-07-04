import streamlit as st
import time
import base64
from datetime import datetime
from zoneinfo import ZoneInfo

st.set_page_config(
    page_title="Our Day Out ✨",
    page_icon="🎉",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800&display=swap');

* { font-family: 'Nunito', sans-serif; }

.stApp {
    background: linear-gradient(160deg, #fff9f0 0%, #ffeef8 50%, #f0f4ff 100%);
}

#MainMenu {visibility: hidden;}
footer     {visibility: hidden;}
header     {visibility: hidden;}

.block-container {
    max-width: 860px !important;
    padding: 2rem 1.5rem !important;
    margin: 0 auto !important;
}

/* ── HERO ── */
.hero {
    background: linear-gradient(135deg, #ff9a9e, #fad0c4, #ffecd2);
    border-radius: 28px;
    padding: 48px 36px;
    text-align: center;
    margin-bottom: 24px;
    box-shadow: 0 8px 32px rgba(255,150,150,0.25);
}

.hero h1 {
    font-size: 2.6em;
    font-weight: 800;
    color: #fff;
    text-shadow: 0 2px 12px rgba(255,100,100,0.3);
    margin: 0 0 8px 0;
    line-height: 1.2;
}

.hero p {
    color: rgba(255,255,255,0.92);
    font-size: 1.05em;
    margin: 0;
    font-weight: 600;
}

.hero-date {
    display: inline-block;
    background: rgba(255,255,255,0.35);
    border-radius: 50px;
    padding: 9px 26px;
    color: white;
    font-weight: 700;
    font-size: 0.95em;
    margin-top: 16px;
    backdrop-filter: blur(6px);
}

/* ── COUNTDOWN ── */
.cd-wrap {
    background: white;
    border-radius: 24px;
    padding: 30px 20px;
    text-align: center;
    margin-bottom: 28px;
    box-shadow: 0 4px 24px rgba(255,150,150,0.15);
    border: 2px solid #ffe0e0;
}

.cd-label {
    font-size: 0.78em;
    font-weight: 700;
    color: #ffaaaa;
    letter-spacing: 3px;
    text-transform: uppercase;
    margin-bottom: 18px;
}

.cd-grid {
    display: flex;
    justify-content: center;
    gap: 14px;
    flex-wrap: wrap;
}

.cd-box {
    background: linear-gradient(135deg, #ff9a9e, #ffc3a0);
    border-radius: 18px;
    padding: 18px 22px;
    min-width: 78px;
    box-shadow: 0 4px 16px rgba(255,150,100,0.3);
}

.cd-num {
    font-size: 2.4em;
    font-weight: 800;
    color: white;
    line-height: 1;
}

.cd-lbl {
    font-size: 0.68em;
    color: rgba(255,255,255,0.85);
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-top: 5px;
}

/* ── SECTION TITLE ── */
.sec-title {
    font-size: 1.15em;
    font-weight: 800;
    color: #ff7b7b;
    margin: 32px 0 14px 0;
    padding-left: 2px;
}

/* ── RUNDOWN ── */
.rd-card {
    background: white;
    border-radius: 18px;
    padding: 18px 20px;
    margin-bottom: 10px;
    box-shadow: 0 3px 16px rgba(0,0,0,0.06);
    border-left: 5px solid #ff9a9e;
    display: flex;
    gap: 16px;
    align-items: flex-start;
}

.rd-left {
    text-align: center;
    min-width: 50px;
}

.rd-emoji { font-size: 1.8em; line-height: 1; }

.rd-time {
    font-size: 0.68em;
    font-weight: 800;
    color: #ff9a9e;
    margin-top: 4px;
}

.rd-title {
    font-size: 1.02em;
    font-weight: 800;
    color: #333;
    margin: 0 0 4px 0;
}

.rd-desc {
    font-size: 0.83em;
    color: #999;
    line-height: 1.55;
    margin: 0;
}

/* ── FOTO GRID ── */
.foto-wrap {
    border-radius: 16px;
    overflow: hidden;
    box-shadow: 0 4px 18px rgba(0,0,0,0.1);
    aspect-ratio: 3/4;
    background: #f5eef8;
    margin-bottom: 10px;
}

.foto-wrap img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
    transition: transform 0.3s ease;
}

.foto-wrap img:hover { transform: scale(1.04); }

/* ── TIKTOK BUTTONS ── */
.tt-btn {
    display: block;
    background: white;
    border: 2px solid #ffb3c6;
    border-radius: 50px;
    padding: 11px 18px;
    text-align: center;
    text-decoration: none !important;
    color: #ff7b7b !important;
    font-size: 0.83em;
    font-weight: 700;
    margin-bottom: 10px;
    box-shadow: 0 3px 12px rgba(255,150,150,0.15);
    transition: background 0.2s, color 0.2s;
}

.tt-btn:hover {
    background: linear-gradient(135deg, #ee1d52, #69c9d0);
    color: white !important;
    border-color: transparent;
}

/* ── FOOTER ── */
.footer {
    background: linear-gradient(135deg, #ff9a9e, #fbc2eb);
    border-radius: 24px;
    padding: 30px 24px;
    text-align: center;
    margin-top: 36px;
    box-shadow: 0 6px 24px rgba(255,150,150,0.25);
}

.footer p {
    color: white;
    margin: 0;
    font-size: 0.92em;
    line-height: 1.7;
    font-weight: 600;
}

/* ── RESPONSIVE HP ── */
@media (max-width: 600px) {
    .hero h1 { font-size: 1.9em; }
    .cd-num  { font-size: 1.9em; }
    .cd-box  { min-width: 62px; padding: 14px 14px; }
}
</style>
""", unsafe_allow_html=True)


# ── HELPER ──
TARGET = datetime(2026, 7, 5, 17, 0, 0)

def get_countdown():
    now  = datetime.now(ZoneInfo("Asia/Jakarta")).replace(tzinfo=None)
    diff = TARGET - now
    if diff.total_seconds() <= 0:
        return None
    total = int(diff.total_seconds())
    return total // 86400, (total % 86400) // 3600, (total % 3600) // 60, total % 60

def img_to_base64(path: str) -> str:
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()


# ════════════════════════════════════════
# HERO
# ════════════════════════════════════════
st.markdown("""
<div class="hero">
    <h1>OBM, Here We Come! 🚀</h1>
    <p>Photobooth · Makan Malam atau Nongkrong</p>
    <div class="hero-date">📅 Minggu, 5 Juli 2026 &nbsp;·&nbsp; 17.00 WIB</div>
</div>
""", unsafe_allow_html=True)


# ════════════════════════════════════════
# COUNTDOWN — placeholder realtime
# ════════════════════════════════════════
cd_slot = st.empty()


# ════════════════════════════════════════
# RUNDOWN
# ════════════════════════════════════════
st.markdown('<p class="sec-title">🗓️ Rundown</p>', unsafe_allow_html=True)

RUNDOWN = [
    ("🚗", "17.00",
     "Jemput",
     "Berangkat dari rumah menuju One Batam Mall."),

    ("📸", "17.30",
     "Photobooth",
     "Dua spot pilihan — Hana Station atau Selfie Time Photobooth di Lt.1 OBM."),

    ("🍜", "19.30",
     "Makan Malam",
     "Makan atau nongkrong santai. Sambil lihat hasil foto bareng — pasti banyak ketawa!"),

    ("🏠", "21.15",
     "Pulang",
     "Antar pulang, target sudah sampai rumah sebelum jam 22.00."),
]

for emoji, jam, judul, desc in RUNDOWN:
    st.markdown(f"""
    <div class="rd-card">
        <div class="rd-left">
            <div class="rd-emoji">{emoji}</div>
            <div class="rd-time">{jam}</div>
        </div>
        <div>
            <p class="rd-title">{judul}</p>
            <p class="rd-desc">{desc}</p>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ════════════════════════════════════════
# INSPIRASI FOTO
# ════════════════════════════════════════
st.markdown('<p class="sec-title">📸 Inspirasi Foto</p>', unsafe_allow_html=True)

PHOTOS = [
    "photo/1.jpeg",
    "photo/2.jpeg",
    "photo/3.jpeg",
    "photo/5.jpeg",
    "photo/4.jpeg",
    "photo/6.jpeg",
]

for i in range(0, len(PHOTOS), 3):
    row  = PHOTOS[i:i+3]
    cols = st.columns(3, gap="small")
    for j, path in enumerate(row):
        with cols[j]:
            try:
                b64 = img_to_base64(path)
                ext = path.split(".")[-1].lower()
                mime = "jpeg" if ext in ["jpg", "jpeg"] else ext
                st.markdown(f"""
                <div class="foto-wrap">
                    <img src="data:image/{mime};base64,{b64}" alt="inspirasi foto">
                </div>
                """, unsafe_allow_html=True)
            except FileNotFoundError:
                st.markdown("""
                <div class="foto-wrap" style="
                    display:flex;
                    align-items:center;
                    justify-content:center;
                    color:#ddd;
                    font-size:0.8em;
                    font-weight:700;
                ">
                    📷
                </div>
                """, unsafe_allow_html=True)

    st.markdown("<div style='margin-bottom:4px'></div>", unsafe_allow_html=True)


# ════════════════════════════════════════
# REFERENSI TIKTOK
# ════════════════════════════════════════
st.markdown('<p class="sec-title">🎵 Referensi TikTok</p>', unsafe_allow_html=True)

TIKTOK = [
     ("Hana Station",        "https://vt.tiktok.com/ZSCbWEKuT/"),
    ("Selfie Time",     "https://vt.tiktok.com/ZSCb7AF6d/"),
    ("Ide Pose",     "https://vt.tiktok.com/ZSCb7QyoC/"),
    ("Ide Pose 2",     "https://vt.tiktok.com/ZSCbvhM8A/"),
]

col1, col2 = st.columns(2, gap="small")
for i, (label, link) in enumerate(TIKTOK):
    with (col1 if i % 2 == 0 else col2):
        st.markdown(f"""
        <a href="{link}" target="_blank" class="tt-btn">🎵 {label}</a>
        """, unsafe_allow_html=True)


# ════════════════════════════════════════
# FOOTER
# ════════════════════════════════════════
st.markdown("""
<div class="footer">
    <p>✨ One Batam Mall &nbsp;·&nbsp; 5 Juli 2026</p>
    <p style="font-size:0.85em; opacity:0.85; margin-top:4px!important">
        Hana Station &amp; Selfie Time Photobooth · Lt.1
    </p>
</div>
""", unsafe_allow_html=True)


# ════════════════════════════════════════
# COUNTDOWN REALTIME LOOP
# ════════════════════════════════════════
while True:
    cd = get_countdown()
    with cd_slot.container():
        if cd:
            d, h, m, s = cd
            st.markdown(f"""
            <div class="cd-wrap">
                <p class="cd-label">mulai dalam</p>
                <div class="cd-grid">
                    <div class="cd-box">
                        <div class="cd-num">{d}</div>
                        <div class="cd-lbl">Hari</div>
                    </div>
                    <div class="cd-box">
                        <div class="cd-num">{h:02d}</div>
                        <div class="cd-lbl">Jam</div>
                    </div>
                    <div class="cd-box">
                        <div class="cd-num">{m:02d}</div>
                        <div class="cd-lbl">Menit</div>
                    </div>
                    <div class="cd-box">
                        <div class="cd-num">{s:02d}</div>
                        <div class="cd-lbl">Detik</div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="cd-wrap">
                <p style="font-size:1.9em;margin:0">🎉</p>
                <p style="color:#ff9a9e;font-size:1.1em;font-weight:800;margin:8px 0 0">
                    Hari ini! Yuk berangkat!
                </p>
            </div>
            """, unsafe_allow_html=True)
    time.sleep(1)