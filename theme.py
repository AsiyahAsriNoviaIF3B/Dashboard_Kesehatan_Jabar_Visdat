import streamlit as st

# Palet Warna Tema Kustom: Biru Medis & Kesehatan Masyarakat Jawa Barat
MEDICAL_PALETTE = [
    "#0369A1", "#0284C7", "#1D4ED8", "#2563EB",
    "#0EA5E9", "#3B82F6", "#1E40AF", "#38BDF8", "#64748B",
]

WILAYAH_COLOR_MAP = {
    "KABUPATEN": "#0369A1",
    "KOTA": "#0EA5E9",
}

KLASIFIKASI_DONUT_MAP = {
    "Kabupaten": "#0369A1",
    "Kota": "#38BDF8",
}


def apply_custom_theme() -> None:
    """Menerapkan tema visual kustom sektor Kesehatan dengan nuansa biru seragam tanpa warna hitam."""
    st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

        :root, html, body, [data-testid="stAppViewContainer"] {
            color-scheme: light !important;
            --primary-color: #0369A1 !important;
        }

        /* Latar Belakang Utama Biru Segar */
        html, body, [class*="css"] {
            font-family: 'Plus Jakarta Sans', sans-serif !important;
            background: linear-gradient(155deg, #E0F2FE 0%, #BAE6FD 52%, #93C5FD 100%) !important;
            background-attachment: fixed !important;
            color: #0F172A;
        }

        div[data-testid="stAppViewContainer"],
        div[data-testid="stMain"],
        section.main {
            background: linear-gradient(155deg, #E0F2FE 0%, #BAE6FD 52%, #93C5FD 100%) !important;
        }

        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}

        header[data-testid="stHeader"] {
            background: rgba(224, 242, 254, 0.92) !important;
            backdrop-filter: blur(12px);
            border-bottom: 1px solid rgba(3, 105, 161, 0.25);
        }

        .block-container {
            padding-top: 3.6rem;
            padding-bottom: 2.2rem;
            max-width: 1440px;
        }

        /* Latar Belakang Sidebar Biru */
        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, #E0F2FE 0%, #BAE6FD 55%, #93C5FD 100%) !important;
            border-right: 1.5px solid rgba(3, 105, 161, 0.28);
        }
        section[data-testid="stSidebar"] .block-container {
            padding-top: 1.5rem;
        }

        section[data-testid="stSidebar"] label,
        section[data-testid="stSidebar"] p,
        section[data-testid="stSidebar"] span,
        section[data-testid="stSidebar"] div[data-testid="stMarkdownContainer"] {
            color: #0C4A6E !important;
        }

        /* Checkbox & Radio Button Biru */
        div[data-testid="stCheckbox"] label span:first-child,
        div[data-baseweb="checkbox"] > div:first-child {
            background-color: #FFFFFF !important;
            border: 1.5px solid #0284C7 !important;
            border-radius: 5px !important;
        }
        div[data-baseweb="checkbox"] input:checked + div,
        div[data-baseweb="checkbox"][aria-checked="true"] > div:first-child,
        div[data-testid="stCheckbox"] label:has(input:checked) span:first-child {
            background-color: #0369A1 !important;
            border-color: #0369A1 !important;
        }
        div[data-baseweb="checkbox"] svg {
            fill: #FFFFFF !important;
            color: #FFFFFF !important;
        }

        div[data-baseweb="radio"] > div:first-child {
            background-color: #FFFFFF !important;
            border: 2px solid #0284C7 !important;
        }
        div[data-baseweb="radio"] input:checked + div,
        div[data-testid="stRadio"] label:has(input:checked) div[data-baseweb="radio"] > div:first-child {
            background-color: #0369A1 !important;
            border-color: #0369A1 !important;
        }
        div[data-baseweb="radio"] > div:first-child > div {
            background-color: #FFFFFF !important;
        }

        .sb-brand {
            padding-bottom: 0.85rem;
            margin-bottom: 0.95rem;
            border-bottom: 1px solid rgba(3, 105, 161, 0.28);
        }
        .sb-brand-tag {
            display: inline-block;
            background: #FFFFFF;
            color: #0369A1;
            border: 1px solid rgba(2, 132, 199, 0.4);
            font-size: 0.65rem;
            font-weight: 800;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            padding: 0.22rem 0.6rem;
            border-radius: 6px;
            margin-bottom: 0.35rem;
        }
        .sb-brand-title {
            font-size: 1.25rem;
            font-weight: 800;
            color: #0C4A6E;
            line-height: 1.22;
            letter-spacing: -0.015em;
        }

        .hero-box {
            background: linear-gradient(120deg, #0C4A6E 0%, #0369A1 52%, #0284C7 100%);
            padding: 1.2rem 1.7rem 1.25rem 1.7rem;
            border-radius: 18px;
            color: #FFFFFF;
            margin-bottom: 1.05rem;
            box-shadow: 0 12px 26px -12px rgba(12, 74, 110, 0.45);
            border: 1px solid rgba(255, 255, 255, 0.28);
            display: flex;
            flex-direction: column;
            gap: 0.72rem;
        }
        .hero-top-row {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 1rem;
            width: 100%;
        }
        .hero-content {
            flex: 1 1 auto;
            min-width: 220px;
        }
        .hero-pill {
            display: inline-block;
            background: rgba(255, 255, 255, 0.16);
            border: 1px solid rgba(255, 255, 255, 0.3);
            color: #F0F9FF;
            padding: 0.24rem 0.78rem;
            border-radius: 999px;
            font-size: 0.68rem;
            font-weight: 700;
            letter-spacing: 0.05em;
            text-transform: uppercase;
            margin-bottom: 0.42rem;
        }
        .hero-box h1 {
            margin: 0;
            font-size: 1.56rem;
            font-weight: 800;
            letter-spacing: -0.02em;
            color: #FFFFFF;
            line-height: 1.2;
            white-space: nowrap;
        }
        .hero-course-sub {
            margin-top: 0.35rem;
            font-size: 0.82rem;
            font-weight: 600;
            color: #BAE6FD;
            letter-spacing: 0.02em;
        }

        .navbar-nakes-anim {
            flex-shrink: 0;
            height: 70px;
            padding: 4px 10px 0 10px;
            border-radius: 14px;
            background: rgba(255, 255, 255, 0.15);
            border: 1px solid rgba(255, 255, 255, 0.28);
            backdrop-filter: blur(6px);
            box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.22), 0 6px 14px rgba(12, 74, 110, 0.25);
            display: flex;
            align-items: flex-end;
            justify-content: center;
            overflow: hidden;
        }
        .navbar-nakes-anim svg { height: 66px; width: auto; display: block; }
        .nav-nakes-a { animation: navFloatA 2.8s ease-in-out infinite; transform-box: fill-box; transform-origin: center bottom; }
        .nav-nakes-b { animation: navFloatB 3.1s ease-in-out infinite; transform-box: fill-box; transform-origin: center bottom; }
        .nav-nakes-c { animation: navFloatC 2.6s ease-in-out infinite; transform-box: fill-box; transform-origin: center bottom; }
        .nav-foliage { animation: navLeafSway 3.5s ease-in-out infinite; transform-box: fill-box; transform-origin: center bottom; }

        @keyframes navFloatA { 0%, 100% { transform: translateY(0px); } 50% { transform: translateY(-2.5px); } }
        @keyframes navFloatB { 0%, 100% { transform: translateY(-1.5px); } 50% { transform: translateY(1.5px); } }
        @keyframes navFloatC { 0%, 100% { transform: translateY(0px); } 50% { transform: translateY(-2px); } }
        @keyframes navLeafSway { 0%, 100% { transform: rotate(-2deg); } 50% { transform: rotate(2.5deg); } }

        .med-glow-strip {
            width: 100%; height: 38px; position: relative; overflow: hidden;
            border-radius: 999px; background: rgba(12, 74, 110, 0.45);
            border: 1px solid rgba(186, 230, 253, 0.45); display: flex; align-items: center;
        }
        .med-glow-track { position: relative; width: 2400px; height: 100%; display: flex; will-change: transform; animation: medContinuousFlow 14s linear infinite; }
        .med-glow-segment { width: 1200px; height: 100%; flex-shrink: 0; position: relative; display: flex; align-items: center; }
        .med-pulse-svg { width: 1200px; height: 38px; display: block; flex-shrink: 0; }
        .med-pulse-line { fill: none; stroke: #BAE6FD; stroke-width: 2.2; stroke-linecap: round; stroke-linejoin: round; }
        .med-icons-sym { position: absolute; inset: 0; width: 1200px; display: grid; grid-template-columns: 600px 600px; align-items: center; pointer-events: none; }
        .med-side-group { display: flex; align-items: center; justify-content: space-between; padding: 0 42px; }
        .med-badge-glow { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 999px; background: rgba(255, 255, 255, 0.16); border: 1px solid rgba(255, 255, 255, 0.5); }
        .med-badge-glow svg { width: 15px; height: 15px; }

        @keyframes medContinuousFlow { 0% { transform: translate3d(0px, 0, 0); } 100% { transform: translate3d(-1200px, 0, 0); } }

        .hero-logo-wrap { flex-shrink: 0; width: 72px; height: 72px; border-radius: 14px; background: rgba(255, 255, 255, 0.16); border: 1px solid rgba(255, 255, 255, 0.3); display: flex; align-items: center; justify-content: center; padding: 7px; }
        .hero-logo-wrap img { max-width: 100%; max-height: 100%; object-fit: contain; }

        .kpi-card {
            background: #FFFFFF;
            border: 1.5px solid #0284C7;
            border-radius: 16px;
            padding: 1rem 1.15rem 0.9rem 1.15rem;
            box-shadow: 0 8px 20px rgba(3, 105, 161, 0.14);
            transition: transform 0.2s ease, box-shadow 0.2s ease, border-color 0.2s ease;
            min-height: 138px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
        }
        .kpi-card:hover { transform: translateY(-2px); box-shadow: 0 12px 24px rgba(3, 105, 161, 0.22); border-color: #0369A1; }
        .kpi-card-compact { min-height: 138px; }
        .kpi-top-row { display: flex; align-items: center; justify-content: space-between; gap: 0.5rem; margin-bottom: 0.25rem; }
        .kpi-title { font-size: 0.69rem; font-weight: 800; text-transform: uppercase; letter-spacing: 0.06em; color: #0369A1; }
        .kpi-value { font-size: 1.44rem; font-weight: 800; line-height: 1.16; letter-spacing: -0.02em; }
        .val-teal { color: #0369A1; }
        .val-green { color: #0284C7; }
        .val-amber { color: #1D4ED8; }
        .val-blue { color: #0C4A6E; }
        .kpi-sub { font-size: 0.74rem; color: #334155; font-weight: 500; margin-top: 0.28rem; line-height: 1.35; }
        .kpi-accent-bar { height: 4px; border-radius: 999px; margin-top: 0.6rem; opacity: 0.96; }

        /* =================================================================
           DROPDOWN SEMUA WILAYAH & KATEGORI BERWARNA BIRU (TANPA HITAM)
           ================================================================= */
        .kpi-dd-wrap { margin-top: 0.5rem; }
        div[data-testid="stSelectbox"],
        div[data-testid="stMultiSelect"] { margin-top: 0 !important; }

        /* Kotak Utama Dropdown Biru Profesional */
        div[data-testid="stSelectbox"] [data-baseweb="select"],
        div[data-testid="stSelectbox"] [data-baseweb="select"] > div,
        div[data-testid="stSelectbox"] [data-baseweb="select"] [data-baseweb="input"],
        div[data-testid="stMultiSelect"] [data-baseweb="select"],
        div[data-testid="stMultiSelect"] [data-baseweb="select"] > div {
            background: linear-gradient(120deg, #0369A1 0%, #0284C7 100%) !important;
            background-color: #0369A1 !important;
            color: #FFFFFF !important;
            border-radius: 12px !important;
        }

        div[data-testid="stSelectbox"] [data-baseweb="select"] > div,
        div[data-testid="stMultiSelect"] [data-baseweb="select"] > div {
            border: 1.5px solid #0C4A6E !important;
            font-size: 0.82rem !important;
            font-weight: 700 !important;
            min-height: 38px !important;
            box-shadow: 0 4px 12px rgba(3, 105, 161, 0.22) !important;
        }

        div[data-testid="stSelectbox"] [data-baseweb="select"] *,
        div[data-testid="stMultiSelect"] [data-baseweb="select"] * {
            background: transparent !important;
            background-color: transparent !important;
            color: #FFFFFF !important;
            -webkit-text-fill-color: #FFFFFF !important;
            opacity: 1 !important;
        }

        div[data-testid="stSelectbox"] [data-baseweb="select"] svg,
        div[data-testid="stMultiSelect"] [data-baseweb="select"] svg {
            fill: #FFFFFF !important;
            color: #FFFFFF !important;
        }

        div[data-testid="stSelectbox"] [data-baseweb="select"] > div:hover,
        div[data-testid="stMultiSelect"] [data-baseweb="select"] > div:hover {
            background: linear-gradient(120deg, #0C4A6E 0%, #0369A1 100%) !important;
            background-color: #0C4A6E !important;
            border-color: #BAE6FD !important;
        }

        /* Popover / Daftar Pilihan Dropdown Berwarna Biru Lembut & Biru Tua */
        div[data-baseweb="popover"],
        div[data-baseweb="popover"] > div,
        div[data-baseweb="popover"] [role="listbox"],
        ul[data-baseweb="menu"],
        ul[role="listbox"] {
            background: #E0F2FE !important;
            background-color: #E0F2FE !important;
            border: 1.5px solid #0284C7 !important;
            border-radius: 12px !important;
            box-shadow: 0 10px 24px rgba(12, 74, 110, 0.25) !important;
        }

        div[data-baseweb="popover"] li,
        div[data-baseweb="popover"] [role="option"],
        ul[data-baseweb="menu"] li,
        ul[role="listbox"] li {
            background: #E0F2FE !important;
            background-color: #E0F2FE !important;
            color: #0C4A6E !important;
            -webkit-text-fill-color: #0C4A6E !important;
            font-weight: 700 !important;
            border-bottom: 1px solid rgba(2, 132, 199, 0.15) !important;
        }

        div[data-baseweb="popover"] li *,
        div[data-baseweb="popover"] [role="option"] *,
        ul[data-baseweb="menu"] li * {
            color: #0C4A6E !important;
            -webkit-text-fill-color: #0C4A6E !important;
        }

        div[data-baseweb="popover"] li:hover,
        div[data-baseweb="popover"] [role="option"]:hover,
        div[data-baseweb="popover"] li[aria-selected="true"],
        div[data-baseweb="popover"] [role="option"][aria-selected="true"],
        ul[data-baseweb="menu"] li:hover,
        ul[data-baseweb="menu"] li[aria-selected="true"] {
            background: #0369A1 !important;
            background-color: #0369A1 !important;
            color: #FFFFFF !important;
            -webkit-text-fill-color: #FFFFFF !important;
        }

        div[data-baseweb="popover"] li:hover *,
        div[data-baseweb="popover"] [role="option"]:hover *,
        div[data-baseweb="popover"] li[aria-selected="true"] *,
        div[data-baseweb="popover"] [role="option"][aria-selected="true"] * {
            color: #FFFFFF !important;
            -webkit-text-fill-color: #FFFFFF !important;
        }

        .insight-strip {
            background: #FFFFFF;
            border: 1.5px solid #0284C7;
            border-left: 5px solid #0369A1;
            border-radius: 14px;
            padding: 0.82rem 1.15rem;
            font-size: 0.84rem;
            line-height: 1.5;
            color: #0F172A;
            margin: 0.75rem 0 1rem 0;
            box-shadow: 0 6px 16px rgba(3, 105, 161, 0.12);
        }
        .insight-badge { color: #0369A1; font-weight: 800; margin-right: 0.35rem; }

        /* Tab Navigasi Seragam Tanpa Garis Bawah Merah */
        div[data-testid="stTabs"] div[role="tablist"],
        .stTabs [data-baseweb="tab-list"] {
            gap: 8px !important;
            background-color: transparent !important;
            border-bottom: 1.5px solid rgba(3, 105, 161, 0.3) !important;
            padding-bottom: 8px !important;
            margin-bottom: 0.95rem !important;
        }
        div[data-testid="stTabs"] div[data-baseweb="tab-highlight"],
        .stTabs [data-baseweb="tab-highlight"],
        div[data-testid="stTabs"] div[data-baseweb="tab-border"],
        .stTabs [data-baseweb="tab-border"] {
            display: none !important;
            background-color: transparent !important;
            height: 0px !important;
        }
        div[data-testid="stTabs"] button[role="tab"],
        div[data-testid="stTabs"] [data-testid="stTab"],
        .stTabs [data-baseweb="tab"] {
            height: 40px !important;
            border-radius: 10px !important;
            padding: 0 16px !important;
            font-weight: 700 !important;
            font-size: 0.84rem !important;
            background-color: #FFFFFF !important;
            background: #FFFFFF !important;
            border: 1.5px solid #0284C7 !important;
            border-bottom: 1.5px solid #0284C7 !important;
            color: #0F172A !important;
            opacity: 1 !important;
        }
        div[data-testid="stTabs"] button[role="tab"] *,
        div[data-testid="stTabs"] [data-testid="stTab"] *,
        .stTabs [data-baseweb="tab"] * {
            color: #0F172A !important;
            -webkit-text-fill-color: #0F172A !important;
            opacity: 1 !important;
        }
        div[data-testid="stTabs"] button[role="tab"]:hover,
        div[data-testid="stTabs"] [data-testid="stTab"]:hover {
            background-color: #F0F9FF !important;
            border-color: #0369A1 !important;
        }
        div[data-testid="stTabs"] button[role="tab"][aria-selected="true"],
        div[data-testid="stTabs"] [data-testid="stTab"][aria-selected="true"],
        .stTabs [aria-selected="true"] {
            background: linear-gradient(120deg, #0369A1 0%, #0284C7 100%) !important;
            border: 1.5px solid #0C4A6E !important;
            border-bottom: 1.5px solid #0C4A6E !important;
            box-shadow: 0 4px 12px rgba(3, 105, 161, 0.25) !important;
        }
        div[data-testid="stTabs"] button[role="tab"][aria-selected="true"] *,
        div[data-testid="stTabs"] [data-testid="stTab"][aria-selected="true"] *,
        .stTabs [aria-selected="true"] * {
            color: #FFFFFF !important;
            -webkit-text-fill-color: #FFFFFF !important;
            opacity: 1 !important;
        }

        div[data-testid="stVerticalBlockBorderWrapper"] {
            background: #FFFFFF !important;
            border: 1.5px solid #0284C7 !important;
            border-radius: 16px !important;
            padding: 1.05rem 1.2rem 1.35rem 1.2rem !important;
            box-shadow: 0 8px 20px rgba(3, 105, 161, 0.14) !important;
            margin-bottom: 0.95rem !important;
        }
        div[data-testid="stVerticalBlockBorderWrapper"]:has(.chart-border-anchor) {
            border: 2.5px solid #0369A1 !important;
            border-radius: 18px !important;
            box-shadow: 0 10px 24px rgba(3, 105, 161, 0.18) !important;
        }

        .section-title { font-size: 0.96rem; font-weight: 800; color: #0C4A6E; margin: 0 0.3rem 0.18rem 0.3rem; line-height: 1.35; }
        .section-desc { font-size: 0.76rem; color: #334155; margin: 0 0.3rem 0.55rem 0.3rem; line-height: 1.45; }

        .chart-takeaway {
            width: calc(100% - 1.5rem);
            margin: 0.45rem auto 1.25rem auto;
            padding: 0.88rem 1.15rem;
            border-radius: 12px;
            border: 1px solid #7DD3FC;
            border-left: 4px solid #0284C7;
            background: #F0F9FF;
            box-shadow: 0 2px 8px rgba(3, 105, 161, 0.08);
            font-size: 0.77rem;
            line-height: 1.55;
            color: #1E293B;
        }
        .chart-takeaway-map { margin-top: 1.2rem; }
        .chart-takeaway b { color: #0369A1; font-weight: 800; }

        .dashboard-desc-card {
            background: #FFFFFF;
            border: 1.5px solid #0284C7;
            border-top: 5px solid #0369A1;
            border-radius: 18px;
            padding: 1.25rem 1.45rem 1.35rem 1.45rem;
            margin-top: 1.05rem;
            box-shadow: 0 10px 24px -10px rgba(3, 105, 161, 0.22);
        }
        .dashboard-desc-header { display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 0.5rem; margin-bottom: 0.45rem; }
        .dashboard-desc-title { font-size: 1rem; font-weight: 800; color: #0C4A6E; margin: 0; }
        .dashboard-desc-chip { background: #E0F2FE; color: #0369A1; border: 1px solid #0284C7; font-size: 0.7rem; font-weight: 700; padding: 0.22rem 0.68rem; border-radius: 999px; }
        .dashboard-desc-text { font-size: 0.83rem; line-height: 1.65; color: #0F172A; margin: 0 0 0.85rem 0; }
        .dashboard-desc-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 0.8rem; margin-top: 0.2rem; }
        .desc-mini-box {
            background: #F0F9FF;
            border: 1px solid #7DD3FC;
            border-radius: 14px;
            padding: 0.85rem 1rem;
            font-size: 0.79rem;
            line-height: 1.55;
            color: #1E293B;
            box-shadow: 0 4px 12px rgba(2, 132, 199, 0.08);
        }
        .desc-mini-box > b:first-child { color: #0369A1; font-size: 0.83rem; display: block; margin-bottom: 0.25rem; }
        .desc-pill-val {
            display: inline;
            background: #DBEAFE;
            color: #0369A1;
            border: 1px solid #0284C7;
            font-weight: 700;
            font-size: 0.74rem;
            padding: 0.04rem 0.48rem;
            border-radius: 6px;
        }

        .academic-footer {
            margin-top: 1.15rem; padding-top: 0.8rem;
            border-top: 1.5px solid rgba(3, 105, 161, 0.3);
            text-align: center; font-size: 0.76rem; color: #0C4A6E; font-weight: 700; line-height: 1.5;
        }

        @media (max-width: 1120px) { .hero-box h1 { white-space: normal; font-size: 1.35rem; } .navbar-nakes-anim { display: none; } }
        @media (max-width: 768px) { .dashboard-desc-grid { grid-template-columns: 1fr; } }
    </style>
    """, unsafe_allow_html=True)


def style_plotly_chart(fig, height: int = 380, margin_t: int = 24):
    """Menerapkan tata letak anti-chartjunk dan tipografi seragam pada grafik Plotly."""
    fig.update_layout(
        height=height,
        font=dict(family="Plus Jakarta Sans, sans-serif", color="#0F172A", size=12),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=16, r=16, t=margin_t, b=16),
        transition=dict(duration=550, easing="cubic-in-out"),
    )
    fig.update_xaxes(showgrid=False, linecolor="#CBD5E1")
    fig.update_yaxes(showgrid=True, gridcolor="rgba(148, 163, 184, 0.25)", zeroline=False)
    return fig