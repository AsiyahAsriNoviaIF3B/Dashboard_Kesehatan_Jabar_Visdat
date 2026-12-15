import base64
from datetime import datetime
from pathlib import Path
from typing import Optional
import pandas as pd
import plotly.express as px
import streamlit as st

from theme import (
    KLASIFIKASI_DONUT_MAP,
    MEDICAL_PALETTE,
    WILAYAH_COLOR_MAP,
    apply_custom_theme,
    style_plotly_chart,
)

st.set_page_config(
    page_title="SDM Kesehatan Jawa Barat | Dashboard Analitik Interaktif",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded",
)

apply_custom_theme()

# ==========================================
# PENGUAT BORDER BIRU PEKAT & PERAPAT GAP ANTAR BAGIAN
# ==========================================
st.markdown(
    """
    <style>
        /* 0. Merapatkan gap vertikal bawaan Streamlit di area utama */
        .main .block-container {
            padding-top: 1.1rem !important;
            padding-bottom: 1.2rem !important;
        }
        .main div[data-testid="stVerticalBlock"] {
            gap: 0.45rem !important;
        }

        /* 1. Pembatas tegas antara Sidebar dan Area Utama */
        section[data-testid="stSidebar"] {
            border-right: 3px solid #0C4A6E !important;
        }
        section[data-testid="stSidebar"] hr {
            border: none !important;
            border-top: 2px solid #0369A1 !important;
            opacity: 0.85 !important;
            margin: 0.65rem 0 !important;
        }

        /* 2. Sembunyikan elemen markdown kosong pembungkus anchor agar tidak muncul kapsul kosong */
        div[data-testid="stElementContainer"]:has(span.chart-border-anchor),
        div.element-container:has(span.chart-border-anchor) {
            display: none !important;
            margin: 0 !important;
            padding: 0 !important;
        }

        /* 3. Border biru pekat HANYA pada kotak luar grafik & tabel (st.container(border=True)) - border bawah dinaikkan */
        div[data-testid="stVerticalBlockBorderWrapper"],
        div[data-testid="stVerticalBlock"][data-test-scroll-behavior] > div:has(> div[data-testid="stVerticalBlock"] span.chart-border-anchor),
        div[data-testid="stColumn"] > div > div[data-testid="stVerticalBlock"] > div:has(> div[data-testid="stVerticalBlock"] span.chart-border-anchor),
        div[data-testid="stTabs"] div[data-testid="stVerticalBlock"] > div:has(> div[data-testid="stVerticalBlock"] span.chart-border-anchor) {
            border: 2.5px solid #0C4A6E !important;
            border-radius: 16px !important;
            background-color: #FFFFFF !important;
            box-shadow: 0 6px 16px rgba(12, 74, 110, 0.14) !important;
            padding: 0.55rem 0.75rem 0.25rem 0.75rem !important;
            margin-bottom: 0.2rem !important;
        }

        /* Hilangkan padding/border ganda pada inner container st.container(border=True) agar border biru naik rapat */
        div[data-testid="stColumn"] > div > div[data-testid="stVerticalBlock"] > div:has(> div[data-testid="stVerticalBlock"] span.chart-border-anchor) > div[data-testid="stVerticalBlock"],
        div[data-testid="stTabs"] div[data-testid="stVerticalBlock"] > div:has(> div[data-testid="stVerticalBlock"] span.chart-border-anchor) > div[data-testid="stVerticalBlock"] {
            padding-bottom: 0 !important;
            gap: 0.3rem !important;
        }
        div[data-testid="stVerticalBlock"]:has(> div > div > span.chart-border-anchor) div[data-testid="stPlotlyChart"],
        div[data-testid="stVerticalBlock"]:has(span.chart-border-anchor) div[data-testid="stPlotlyChart"] {
            margin-bottom: -0.25rem !important;
        }

        /* 4. Border biru pekat pada Kartu KPI & Kotak Ringkasan (gap dirapatkan) */
        .kpi-card {
            border: 2.5px solid #0C4A6E !important;
            box-shadow: 0 5px 14px rgba(12, 74, 110, 0.12) !important;
            margin-bottom: 0 !important;
        }
        .kpi-dd-wrap {
            margin-top: -0.25rem !important;
            margin-bottom: 0 !important;
        }
        .insight-strip {
            border: 2.5px solid #0C4A6E !important;
            border-left: 7px solid #0369A1 !important;
            background: #FFFFFF !important;
            margin-top: 0.15rem !important;
            margin-bottom: 0.2rem !important;
        }
        .chart-takeaway {
            border: 2px solid #0369A1 !important;
            border-left: 6px solid #0C4A6E !important;
            background: #F0F9FF !important;
            margin-top: 0.15rem !important;
            margin-bottom: 0.15rem !important;
            padding: 0.5rem 0.7rem !important;
        }
        .dashboard-desc-card {
            border: 2.5px solid #0C4A6E !important;
            margin-top: 0.2rem !important;
        }
        .desc-mini-box {
            border: 2px solid #0369A1 !important;
        }

        /* 5. Border biru pekat pada Dropdown & Tab Navigasi */
        div[data-baseweb="select"] > div {
            border: 2.5px solid #0C4A6E !important;
            border-radius: 10px !important;
            background-color: #FFFFFF !important;
        }
        div[data-testid="stTabs"] {
            margin-top: 0.1rem !important;
            margin-bottom: 0 !important;
        }
        button[data-baseweb="tab"] {
            border: 2px solid #0C4A6E !important;
            border-radius: 10px !important;
            margin-right: 6px !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

KOORDINAT_JABAR = {
    "KABUPATEN BANDUNG": (-7.0253, 107.5200),
    "KABUPATEN BANDUNG BARAT": (-6.8456, 107.4793),
    "KABUPATEN BEKASI": (-6.2466, 107.1695),
    "KABUPATEN BOGOR": (-6.5971, 106.7996),
    "KABUPATEN CIAMIS": (-7.3256, 108.3539),
    "KABUPATEN CIANJUR": (-6.8168, 107.1425),
    "KABUPATEN CIREBON": (-6.7623, 108.4765),
    "KABUPATEN GARUT": (-7.2279, 107.9087),
    "KABUPATEN INDRAMAYU": (-6.3276, 108.3249),
    "KABUPATEN KARAWANG": (-6.3064, 107.2952),
    "KABUPATEN KUNINGAN": (-6.9756, 108.4836),
    "KABUPATEN MAJALENGKA": (-6.8364, 108.2278),
    "KABUPATEN PANGANDARAN": (-7.6889, 108.6500),
    "KABUPATEN PURWAKARTA": (-6.5569, 107.4436),
    "KABUPATEN SUBANG": (-6.5716, 107.7587),
    "KABUPATEN SUKABUMI": (-6.9277, 106.9271),
    "KABUPATEN SUMEDANG": (-6.8589, 107.9275),
    "KABUPATEN TASIKMALAYA": (-7.3596, 108.1136),
    "KOTA BANDUNG": (-6.9175, 107.6191),
    "KOTA BANJAR": (-7.3744, 108.5327),
    "KOTA BEKASI": (-6.2383, 106.9756),
    "KOTA BOGOR": (-6.5944, 106.7892),
    "KOTA CIMAHI": (-6.8841, 107.5413),
    "KOTA CIREBON": (-6.7320, 108.5523),
    "KOTA DEPOK": (-6.4025, 106.7942),
    "KOTA SUKABUMI": (-6.9237, 106.9287),
    "KOTA TASIKMALAYA": (-7.3274, 108.2207),
}


@st.cache_data
def load_data() -> pd.DataFrame:
    base_dir = Path(__file__).resolve().parent
    candidates = [
        base_dir / "DATA" / "tenaga_kesehatan_bersih.csv",
        base_dir / "data" / "tenaga_kesehatan_bersih.csv",
        base_dir / "tenaga_kesehatan_bersih.csv",
        Path("DATA/tenaga_kesehatan_bersih.csv"),
        Path("data/tenaga_kesehatan_bersih.csv"),
        Path("tenaga_kesehatan_bersih.csv"),
    ]
    csv_file = next((p for p in candidates if p.is_file()), None)
    if csv_file is None:
        raise FileNotFoundError(
            "File 'tenaga_kesehatan_bersih.csv' tidak ditemukan di folder DATA/ atau root proyek."
        )

    df = pd.read_csv(csv_file)
    df["nama_kabupaten_kota"] = df["nama_kabupaten_kota"].astype(str).str.strip().str.upper()
    df["kategori"] = df["kategori"].astype(str).str.strip().str.upper()
    df["jumlah"] = pd.to_numeric(df["jumlah"], errors="coerce").fillna(0)
    df["tahun"] = pd.to_numeric(df["tahun"], errors="coerce").astype(int)
    df["tipe_wilayah"] = df["nama_kabupaten_kota"].apply(
        lambda x: "KOTA" if x.startswith("KOTA") else "KABUPATEN"
    )
    df["wilayah_ringkas"] = (
        df["nama_kabupaten_kota"]
        .str.replace("KABUPATEN ", "Kab. ", regex=False)
        .str.replace("KOTA ", "Kota ", regex=False)
    )
    return df


@st.cache_data
def get_logo_base64() -> Optional[str]:
    base_dir = Path(__file__).resolve().parent
    candidates = [
        base_dir / "assets" / "logo_jabar.png",
        base_dir / "assets" / "logo_jawa_barat.png",
        base_dir / "logo_jabar.png",
        base_dir / "logo_jawa_barat.png",
        Path("assets/logo_jabar.png"),
        Path("logo_jabar.png"),
    ]
    logo_file = next((p for p in candidates if p.is_file()), None)
    if logo_file is None:
        return None

    mime = "image/jpeg" if logo_file.suffix.lower() in {".jpg", ".jpeg"} else "image/png"
    encoded = base64.b64encode(logo_file.read_bytes()).decode("utf-8")
    return f"data:{mime};base64,{encoded}"


def plotly_clickable(fig, key: str):
    try:
        return st.plotly_chart(
            fig,
            use_container_width=True,
            key=key,
            on_select="rerun",
            selection_mode=("points",),
        )
    except TypeError:
        st.plotly_chart(fig, use_container_width=True, key=key)
        return None


def extract_selected_point(event):
    if not event:
        return None
    sel = event.get("selection") if isinstance(event, dict) else getattr(event, "selection", None)
    if not sel:
        return None
    points = sel.get("points") if isinstance(sel, dict) else getattr(sel, "points", None)
    if points and len(points) > 0:
        return points[0]
    return None


def on_dropdown_change():
    st.session_state["_last_map_click"] = None
    st.session_state["_last_bar_wil_click"] = None
    st.session_state["_last_bar_kat_click"] = None


if "fokus_wilayah" not in st.session_state:
    st.session_state["fokus_wilayah"] = "Semua Wilayah"
if "fokus_kategori" not in st.session_state:
    st.session_state["fokus_kategori"] = "Semua Kategori"

df = load_data()

tahun_list = sorted(df["tahun"].unique())
wilayah_list = sorted(df["nama_kabupaten_kota"].unique())
kategori_list = sorted(df["kategori"].unique())

# ==========================================
# SIDEBAR FILTER GLOBAL
# ==========================================
with st.sidebar:
    st.markdown(
        '<div class="sb-brand">'
        '<div class="sb-brand-tag">Open Data Jawa Barat</div>'
        '<div class="sb-brand-title">Portal Analitik<br>SDM Kesehatan</div>'
        '</div>',
        unsafe_allow_html=True,
    )

    st.markdown("**Filter Global Eksplorasi**")

    semua_tahun = st.checkbox("Semua Tahun (2020–2025)", value=True)
    if semua_tahun:
        selected_tahun = tahun_list
    else:
        default_yrs = [y for y in [2024, 2025] if y in tahun_list] or tahun_list[-2:]
        selected_tahun = st.multiselect("Pilih Tahun", options=tahun_list, default=default_yrs)

    st.divider()

    jenis_wilayah = st.radio(
        "Klasifikasi Wilayah",
        options=["Semua (27)", "Kabupaten (18)", "Kota (9)"],
    )
    if jenis_wilayah == "Kabupaten (18)":
        pool_wilayah = [w for w in wilayah_list if w.startswith("KABUPATEN")]
    elif jenis_wilayah == "Kota (9)":
        pool_wilayah = [w for w in wilayah_list if w.startswith("KOTA")]
    else:
        pool_wilayah = wilayah_list

    filter_spesifik = st.checkbox("Filter Kab/Kota Tertentu", value=False)
    if filter_spesifik:
        selected_wilayah = st.multiselect(
            "Pilih Kabupaten/Kota",
            options=pool_wilayah,
            default=pool_wilayah[:5],
        )
    else:
        selected_wilayah = pool_wilayah

    st.divider()

    semua_profesi = st.checkbox("Semua Kategori Profesi (9)", value=True)
    if semua_profesi:
        selected_kategori = kategori_list
    else:
        default_cats = [c for c in ["PERAWAT", "BIDAN", "DOKTER"] if c in kategori_list] or kategori_list[:3]
        selected_kategori = st.multiselect(
            "Pilih Profesi",
            options=kategori_list,
            default=default_cats,
        )

    if st.session_state["fokus_wilayah"] != "Semua Wilayah" or st.session_state["fokus_kategori"] != "Semua Kategori":
        st.write("")
        if st.button("🔄 Reset Fokus ke Semua Wilayah & Kategori", use_container_width=True):
            st.session_state["fokus_wilayah"] = "Semua Wilayah"
            st.session_state["fokus_kategori"] = "Semua Kategori"
            on_dropdown_change()
            st.rerun()

    st.caption(
        f"Sidebar Aktif: **{len(selected_tahun)}** tahun • **{len(selected_wilayah)}** wilayah • **{len(selected_kategori)}** profesi"
    )

if not selected_tahun or not selected_wilayah or not selected_kategori:
    st.warning("Pilih minimal satu opsi pada setiap filter di sidebar.")
    st.stop()

df_sidebar = df[
    (df["tahun"].isin(selected_tahun))
    & (df["nama_kabupaten_kota"].isin(selected_wilayah))
    & (df["kategori"].isin(selected_kategori))
].copy()

if df_sidebar.empty:
    st.warning("Tidak ada data untuk kombinasi filter saat ini.")
    st.stop()

avail_wil_ranked = (
    df_sidebar.groupby("wilayah_ringkas", as_index=False)["jumlah"]
    .sum()
    .sort_values("jumlah", ascending=False)["wilayah_ringkas"]
    .tolist()
)
avail_kat_ranked = (
    df_sidebar.groupby("kategori", as_index=False)["jumlah"]
    .sum()
    .sort_values("jumlah", ascending=False)["kategori"]
    .tolist()
)

wilayah_dropdown_opts = ["Semua Wilayah"] + avail_wil_ranked
kategori_dropdown_opts = ["Semua Kategori"] + avail_kat_ranked

if st.session_state["fokus_wilayah"] not in wilayah_dropdown_opts:
    st.session_state["fokus_wilayah"] = "Semua Wilayah"
if st.session_state["fokus_kategori"] not in kategori_dropdown_opts:
    st.session_state["fokus_kategori"] = "Semua Kategori"

aktif_wil = st.session_state["fokus_wilayah"]
aktif_kat = st.session_state["fokus_kategori"]

# ==========================================
# SINGLE SOURCE OF TRUTH: DATASET TERSINKRONISASI
# ==========================================
df_for_wil_rank = (
    df_sidebar if aktif_kat == "Semua Kategori" else df_sidebar[df_sidebar["kategori"] == aktif_kat]
)
total_for_wil_rank = df_for_wil_rank["jumlah"].sum()

per_wilayah_rank = (
    df_for_wil_rank.groupby(["nama_kabupaten_kota", "wilayah_ringkas", "tipe_wilayah"], as_index=False)["jumlah"]
    .sum()
    .sort_values("jumlah", ascending=False)
    .reset_index(drop=True)
)
per_wilayah_rank["peringkat"] = per_wilayah_rank.index + 1
per_wilayah_rank["share_pct"] = (
    (per_wilayah_rank["jumlah"] / total_for_wil_rank * 100) if total_for_wil_rank > 0 else 0.0
)

dom_per_wil = (
    df_for_wil_rank.groupby(["nama_kabupaten_kota", "kategori"], as_index=False)["jumlah"]
    .sum()
    .sort_values(["nama_kabupaten_kota", "jumlah"], ascending=[True, False])
    .drop_duplicates("nama_kabupaten_kota")
    .rename(columns={"kategori": "profesi_dominan", "jumlah": "jumlah_dominan"})
)
per_wilayah_rank = per_wilayah_rank.merge(dom_per_wil, on="nama_kabupaten_kota", how="left")

df_for_kat_rank = (
    df_sidebar if aktif_wil == "Semua Wilayah" else df_sidebar[df_sidebar["wilayah_ringkas"] == aktif_wil]
)
total_for_kat_rank = df_for_kat_rank["jumlah"].sum()

per_kat_rank = (
    df_for_kat_rank.groupby("kategori", as_index=False)["jumlah"]
    .sum()
    .sort_values("jumlah", ascending=False)
    .reset_index(drop=True)
)
per_kat_rank["peringkat"] = per_kat_rank.index + 1
per_kat_rank["share_pct"] = (
    (per_kat_rank["jumlah"] / total_for_kat_rank * 100) if total_for_kat_rank > 0 else 0.0
)

df_active = df_sidebar.copy()
if aktif_wil != "Semua Wilayah":
    df_active = df_active[df_active["wilayah_ringkas"] == aktif_wil]
if aktif_kat != "Semua Kategori":
    df_active = df_active[df_active["kategori"] == aktif_kat]

total_active = df_active["jumlah"].sum()
jml_wil_active = df_active["wilayah_ringkas"].nunique()
rata_per_wil_active = (total_active / jml_wil_active) if jml_wil_active > 0 else 0.0

if aktif_wil == "Semua Wilayah":
    row_w = per_wilayah_rank.iloc[0]
    card_w_title = "WILAYAH TERTINGGI"
else:
    row_w = per_wilayah_rank[per_wilayah_rank["wilayah_ringkas"] == aktif_wil].iloc[0]
    card_w_title = "WILAYAH TERPILIH"

if aktif_kat == "Semua Kategori":
    row_k = per_kat_rank.iloc[0]
    card_k_title = "KATEGORI DOMINAN"
else:
    row_k = per_kat_rank[per_kat_rank["kategori"] == aktif_kat].iloc[0]
    card_k_title = "KATEGORI TERPILIH"

per_tahun_active = df_active.groupby("tahun", as_index=False)["jumlah"].sum().sort_values("tahun")
if len(per_tahun_active) >= 2 and per_tahun_active.iloc[0]["jumlah"] > 0:
    val_awal = per_tahun_active.iloc[0]["jumlah"]
    val_akhir = per_tahun_active.iloc[-1]["jumlah"]
    growth_pct = ((val_akhir - val_awal) / val_awal) * 100
    growth_str = f"{growth_pct:+.1f}%"
    growth_sub = (
        f"{int(per_tahun_active.iloc[0]['tahun'])} ({val_awal:,.0f}) → "
        f"{int(per_tahun_active.iloc[-1]['tahun'])} ({val_akhir:,.0f})"
    )
else:
    growth_pct = 0.0
    growth_str = "—"
    growth_sub = "Pilih minimal 2 tahun untuk pertumbuhan"

periode_str = f"{min(selected_tahun)}–{max(selected_tahun)}" if len(selected_tahun) > 1 else str(selected_tahun[0])
konteks_label = f"{aktif_wil} • {aktif_kat}"

df_tipe_all = df_for_wil_rank.groupby("tipe_wilayah", as_index=False)["jumlah"].sum()
kab_val = float(df_tipe_all[df_tipe_all["tipe_wilayah"] == "KABUPATEN"]["jumlah"].sum())
kota_val = float(df_tipe_all[df_tipe_all["tipe_wilayah"] == "KOTA"]["jumlah"].sum())
tot_tipe = kab_val + kota_val
kab_pct = (kab_val / tot_tipe * 100) if tot_tipe > 0 else 0.0
kota_pct = (kota_val / tot_tipe * 100) if tot_tipe > 0 else 0.0

top3_wil_text = ", ".join(
    f"{r['wilayah_ringkas']} ({r['jumlah']:,.0f})" for _, r in per_wilayah_rank.head(3).iterrows()
)
top3_kat_text = ", ".join(
    f"{r['kategori']} ({r['share_pct']:.1f}%)" for _, r in per_kat_rank.head(3).iterrows()
)

# ==========================================
# NAVBAR / HERO BANNER
# ==========================================
logo_src = get_logo_base64()
logo_html = f'<div class="hero-logo-wrap"><img src="{logo_src}" alt="Logo Provinsi Jawa Barat" /></div>' if logo_src else ""

navbar_nakes_svg = (
    '<div class="navbar-nakes-anim" title="Tenaga Medis &amp; Kesehatan Puskesmas Jawa Barat">'
    '<svg viewBox="0 0 185 68" xmlns="http://www.w3.org/2000/svg">'
    '<g class="nav-foliage">'
    '<path d="M12 66 C8 50, 14 38, 22 44 C26 48, 22 58, 18 66 Z" fill="#38BDF8" opacity="0.45"/>'
    '<path d="M168 66 C172 48, 166 36, 158 43 C154 47, 158 58, 162 66 Z" fill="#7DD3FC" opacity="0.45"/>'
    '</g>'
    '<g class="nav-nakes-a">'
    '<circle cx="46" cy="21" r="10" fill="#FDE68A"/>'
    '<path d="M36 19 C36 11, 56 11, 56 19 C52 15, 40 15, 36 19 Z" fill="#1E293B"/>'
    '<circle cx="43" cy="21" r="1.2" fill="#0F172A"/>'
    '<circle cx="49" cy="21" r="1.2" fill="#0F172A"/>'
    '<path d="M43.5 25 Q46 27.5 48.5 25" stroke="#0F172A" stroke-width="1.3" fill="none" stroke-linecap="round"/>'
    '<rect x="33" y="32" width="26" height="34" rx="8" fill="#FFFFFF"/>'
    '<path d="M41 32 L46 42 L51 32" fill="#0284C7"/>'
    '<circle cx="51" cy="43" r="2.3" fill="#94A3B8"/>'
    '</g>'
    '<g class="nav-nakes-b">'
    '<circle cx="92" cy="18" r="10.5" fill="#FCD34D"/>'
    '<rect x="84" y="5" width="16" height="5" rx="2" fill="#FFFFFF"/>'
    '<path d="M91 6.2 H93 V8.8 H91 Z M89.7 7.5 H94.3 V8.5 H89.7 Z" fill="#EF4444"/>'
    '<circle cx="89" cy="18" r="1.2" fill="#0F172A"/>'
    '<circle cx="95" cy="18" r="1.2" fill="#0F172A"/>'
    '<path d="M89.5 22 Q92 24.8 94.5 22" stroke="#0F172A" stroke-width="1.3" fill="none" stroke-linecap="round"/>'
    '<rect x="78" y="30" width="28" height="36" rx="9" fill="#38BDF8"/>'
    '<path d="M86 30 L92 39 L98 30" fill="#E0F2FE"/>'
    '</g>'
    '<g class="nav-nakes-c">'
    '<circle cx="138" cy="22" r="9.8" fill="#FDE68A"/>'
    '<path d="M128 20 C128 11, 148 11, 148 20 Z" fill="#0F172A"/>'
    '<circle cx="135" cy="22" r="1.2" fill="#0F172A"/>'
    '<circle cx="141" cy="22" r="1.2" fill="#0F172A"/>'
    '<path d="M135.5 26 Q138 28.2 140.5 26" stroke="#0F172A" stroke-width="1.3" fill="none" stroke-linecap="round"/>'
    '<rect x="125" y="33" width="26" height="33" rx="8" fill="#10B981"/>'
    '<rect x="134" y="42" width="8" height="10" rx="1.5" fill="#FFFFFF" opacity="0.9"/>'
    '</g>'
    '</svg>'
    '</div>'
)

ekg_segment_html = (
    '<div class="med-glow-segment">'
    '<svg class="med-pulse-svg" viewBox="0 0 1200 38" preserveAspectRatio="none">'
    '<polyline class="med-pulse-line" points="0,19 180,19 195,19 203,8 212,30 221,5 230,27 238,19 420,19 435,19 443,8 452,30 461,5 470,27 478,19 780,19 795,19 803,8 812,30 821,5 830,27 838,19 1020,19 1035,19 1043,8 1052,30 1061,5 1070,27 1078,19 1200,19"/>'
    '</svg>'
    '<div class="med-icons-sym">'
    '<div class="med-side-group">'
    '<span class="med-badge-glow"><svg viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2.5"><path d="M12 5v14M5 12h14"/></svg></span>'
    '<span class="med-badge-glow"><svg viewBox="0 0 24 24" fill="none" stroke="#BAE6FD" stroke-width="2.2"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"/></svg></span>'
    '<span class="med-badge-glow"><svg viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2.2"><circle cx="12" cy="12" r="9"/><path d="M12 8v8M8 12h8"/></svg></span>'
    '</div>'
    '<div class="med-side-group">'
    '<span class="med-badge-glow"><svg viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2.5"><path d="M12 5v14M5 12h14"/></svg></span>'
    '<span class="med-badge-glow"><svg viewBox="0 0 24 24" fill="none" stroke="#BAE6FD" stroke-width="2.2"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"/></svg></span>'
    '<span class="med-badge-glow"><svg viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2.2"><circle cx="12" cy="12" r="9"/><path d="M12 8v8M8 12h8"/></svg></span>'
    '</div>'
    '</div>'
    '</div>'
)

st.markdown(
    f'<div class="hero-box" style="border: 3px solid #0C4A6E; margin-bottom: 0.35rem;">'
    f'<div class="hero-top-row">'
    f'<div class="hero-content">'
    f'<span class="hero-pill">Open Data Provinsi Jawa Barat • Galura Jabar</span>'
    f'<h1>Sebaran Tenaga Medis &amp; Kesehatan Puskesmas Jawa Barat</h1>'
    f'<div class="hero-course-sub">Dashboard Analitik Distribusi, Tren Pertumbuhan &amp; Komposisi Profesi ({periode_str})</div>'
    f'</div>'
    f'{navbar_nakes_svg}'
    f'{logo_html}'
    f'</div>'
    f'<div class="med-glow-strip"><div class="med-glow-track">{ekg_segment_html}{ekg_segment_html}</div></div>'
    f'</div>',
    unsafe_allow_html=True,
)

# ==========================================
# 4 KARTU KPI INTERAKTIF + DROPDOWN FOKUS
# ==========================================
k1, k2, k3, k4 = st.columns(4)

with k1:
    st.markdown(
        f'<div class="kpi-card kpi-card-compact">'
        f'<div>'
        f'<div class="kpi-top-row"><span class="kpi-title">TOTAL SDM KESEHATAN</span></div>'
        f'<div class="kpi-value val-teal">{total_active:,.0f}</div>'
        f'<div class="kpi-sub">Akumulasi orang pada {jml_wil_active} wilayah aktif</div>'
        f'</div>'
        f'<div class="kpi-accent-bar" style="background: linear-gradient(90deg, #0C4A6E, #0369A1);"></div>'
        f'</div>',
        unsafe_allow_html=True,
    )

with k2:
    st.markdown(
        f'<div class="kpi-card">'
        f'<div>'
        f'<div class="kpi-top-row"><span class="kpi-title">{card_w_title}</span></div>'
        f'<div class="kpi-value val-green">{row_w["wilayah_ringkas"]}</div>'
        f'<div class="kpi-sub"><b>{row_w["jumlah"]:,.0f}</b> orang ({row_w["share_pct"]:.1f}% • Peringkat #{int(row_w["peringkat"])})</div>'
        f'</div>'
        f'<div class="kpi-accent-bar" style="background: linear-gradient(90deg, #0C4A6E, #0284C7);"></div>'
        f'</div>',
        unsafe_allow_html=True,
    )
    st.markdown('<div class="kpi-dd-wrap">', unsafe_allow_html=True)
    st.selectbox(
        "Fokus Wilayah",
        options=wilayah_dropdown_opts,
        key="fokus_wilayah",
        on_change=on_dropdown_change,
        label_visibility="collapsed",
    )
    st.markdown("</div>", unsafe_allow_html=True)

with k3:
    st.markdown(
        f'<div class="kpi-card">'
        f'<div>'
        f'<div class="kpi-top-row"><span class="kpi-title">{card_k_title}</span></div>'
        f'<div class="kpi-value val-amber">{row_k["kategori"].title()}</div>'
        f'<div class="kpi-sub"><b>{row_k["jumlah"]:,.0f}</b> orang ({row_k["share_pct"]:.1f}% • Peringkat #{int(row_k["peringkat"])})</div>'
        f'</div>'
        f'<div class="kpi-accent-bar" style="background: linear-gradient(90deg, #0C4A6E, #1D4ED8);"></div>'
        f'</div>',
        unsafe_allow_html=True,
    )
    st.markdown('<div class="kpi-dd-wrap">', unsafe_allow_html=True)
    st.selectbox(
        "Fokus Kategori",
        options=kategori_dropdown_opts,
        key="fokus_kategori",
        on_change=on_dropdown_change,
        label_visibility="collapsed",
    )
    st.markdown("</div>", unsafe_allow_html=True)

with k4:
    st.markdown(
        f'<div class="kpi-card kpi-card-compact">'
        f'<div>'
        f'<div class="kpi-top-row"><span class="kpi-title">PERTUMBUHAN PERIODE</span></div>'
        f'<div class="kpi-value val-blue">{growth_str}</div>'
        f'<div class="kpi-sub">{growth_sub}</div>'
        f'</div>'
        f'<div class="kpi-accent-bar" style="background: linear-gradient(90deg, #0C4A6E, #0284C7);"></div>'
        f'</div>',
        unsafe_allow_html=True,
    )

st.markdown(
    f'<div class="insight-strip"><span class="insight-badge">Sorotan Konteks Aktif:</span> '
    f'Menampilkan <b>{konteks_label}</b> ({periode_str}) dengan rata-rata <b>{rata_per_wil_active:,.0f}</b> tenaga kesehatan per wilayah. '
    f'Klik titik pada peta atau batang grafik di bawah untuk menyorot wilayah maupun profesi tertentu secara langsung.</div>',
    unsafe_allow_html=True,
)

# ==========================================
# TAB NAVIGASI VISUALISASI (9 GRAFIK INTERAKTIF)
# ==========================================
tab_peta, tab_tren, tab_hierarki, tab_data = st.tabs([
    "🗺️ Peta & Peringkat Wilayah",
    "📈 Tren Tahunan",
    "🧬 Hierarki, Heatmap & Distribusi",
    "📄 Tabel & Ekspor Data",
])

with tab_peta:
    col_map, col_rank = st.columns([1.25, 1])

    with col_map:
        with st.container(border=True):
            st.markdown('<span class="chart-border-anchor"></span>', unsafe_allow_html=True)
            st.markdown(
                f'<div class="section-title">1. Peta Geospasial: {row_w["wilayah_ringkas"]} Memimpin dengan {row_w["jumlah"]:,.0f} SDM ({row_w["share_pct"]:.1f}%)</div>',
                unsafe_allow_html=True,
            )
            st.markdown(
                '<div class="section-desc">Ukuran lingkaran merepresentasikan volume SDM kesehatan di tiap kabupaten/kota. Klik titik wilayah untuk memfokuskan analisis.</div>',
                unsafe_allow_html=True,
            )

            df_map = per_wilayah_rank.copy()
            df_map["lat"] = df_map["nama_kabupaten_kota"].map(lambda x: KOORDINAT_JABAR.get(x, (None, None))[0])
            df_map["lon"] = df_map["nama_kabupaten_kota"].map(lambda x: KOORDINAT_JABAR.get(x, (None, None))[1])
            df_map = df_map.dropna(subset=["lat", "lon"])

            try:
                fig_map = px.scatter_map(
                    df_map,
                    lat="lat",
                    lon="lon",
                    size="jumlah",
                    color="tipe_wilayah",
                    hover_name="wilayah_ringkas",
                    hover_data={"jumlah": ":,.0f", "share_pct": ":.1f", "profesi_dominan": True, "lat": False, "lon": False},
                    color_discrete_map=WILAYAH_COLOR_MAP,
                    size_max=34,
                    zoom=7.1,
                    center={"lat": -6.92, "lon": 107.65},
                    map_style="carto-positron",
                )
            except AttributeError:
                fig_map = px.scatter_mapbox(
                    df_map,
                    lat="lat",
                    lon="lon",
                    size="jumlah",
                    color="tipe_wilayah",
                    hover_name="wilayah_ringkas",
                    hover_data={"jumlah": ":,.0f", "share_pct": ":.1f", "profesi_dominan": True, "lat": False, "lon": False},
                    color_discrete_map=WILAYAH_COLOR_MAP,
                    size_max=34,
                    zoom=7.1,
                    center={"lat": -6.92, "lon": 107.65},
                    mapbox_style="carto-positron",
                )

            fig_map.update_layout(
                height=420,
                margin=dict(l=0, r=0, t=6, b=0),
                legend=dict(
                    orientation="h",
                    yanchor="bottom",
                    y=0.02,
                    xanchor="left",
                    x=0.02,
                    bgcolor="rgba(255,255,255,0.94)",
                    bordercolor="#0C4A6E",
                    borderwidth=1.5,
                    font=dict(color="#0F172A"),
                ),
            )
            map_ev = plotly_clickable(fig_map, key="map_jabar")
            pt_map = extract_selected_point(map_ev)
            if pt_map and pt_map != st.session_state.get("_last_map_click"):
                st.session_state["_last_map_click"] = pt_map
                clicked_wil = pt_map.get("hovertext")
                if clicked_wil in wilayah_dropdown_opts:
                    st.session_state["fokus_wilayah"] = clicked_wil
                    st.rerun()

            wil_terendah = per_wilayah_rank.iloc[-1]
            st.markdown(
                f'<div class="chart-takeaway chart-takeaway-map">'
                f'<b>Temuan Utama:</b> Tiga pusat konsentrasi tertinggi berada di <b>{top3_wil_text}</b>, '
                f'sedangkan kapasitas terendah tercatat di <b>{wil_terendah["wilayah_ringkas"]}</b> ({wil_terendah["jumlah"]:,.0f} orang).<br>'
                f'<b>Makna Data:</b> Gelembung besar terkonsentrasi pada kabupaten berluas wilayah besar dan berpenduduk padat karena tingginya jumlah unit Puskesmas yang dilayani.'
                f'</div>',
                unsafe_allow_html=True,
            )

    with col_rank:
        with st.container(border=True):
            st.markdown('<span class="chart-border-anchor"></span>', unsafe_allow_html=True)
            top1_name = per_wilayah_rank.iloc[0]["wilayah_ringkas"]
            top1_share = per_wilayah_rank.iloc[0]["share_pct"]
            top10_share_sum = per_wilayah_rank.head(10)["share_pct"].sum()
            st.markdown(
                f'<div class="section-title">2. Top 10 Wilayah: {top1_name} Memimpin, 10 Teratas Kuasai {top10_share_sum:.1f}% SDM</div>',
                unsafe_allow_html=True,
            )
            st.markdown(
                '<div class="section-desc">Peringkat 10 kabupaten/kota dengan akumulasi tenaga kesehatan tertinggi pada konteks aktif.</div>',
                unsafe_allow_html=True,
            )

            df_top10 = per_wilayah_rank.head(10).sort_values("jumlah", ascending=True)
            fig_bar_wil = px.bar(
                df_top10,
                x="jumlah",
                y="wilayah_ringkas",
                orientation="h",
                text="jumlah",
                color="tipe_wilayah",
                color_discrete_map={"KABUPATEN": "#0369A1", "KOTA": "#38BDF8"},
                labels={"jumlah": "Jumlah SDM", "wilayah_ringkas": ""},
            )
            fig_bar_wil.update_traces(
                texttemplate="%{text:,.0f}",
                textposition="outside",
                textfont=dict(color="#0F172A", size=11),
                cliponaxis=False,
            )
            fig_bar_wil.update_layout(showlegend=False)
            style_plotly_chart(fig_bar_wil, height=250, margin_t=10)
            bar_wil_ev = plotly_clickable(fig_bar_wil, key="bar_top10_wil")
            pt_bw = extract_selected_point(bar_wil_ev)
            if pt_bw and pt_bw != st.session_state.get("_last_bar_wil_click"):
                st.session_state["_last_bar_wil_click"] = pt_bw
                w_sel = pt_bw.get("y")
                if w_sel in wilayah_dropdown_opts:
                    st.session_state["fokus_wilayah"] = w_sel
                    st.rerun()

            st.markdown(
                f'<div class="chart-takeaway">'
                f'<b>Temuan Utama:</b> <b>{top1_name}</b> menyumbang <b>{top1_share:.1f}%</b> dari total provinsi, dan 10 besar wilayah menghimpun <b>{top10_share_sum:.1f}%</b> seluruh SDM.<br>'
                f'<b>Makna Data:</b> Lebih dari separuh tenaga kesehatan Jawa Barat terpusat pada sepertiga wilayah teratas, menegaskan ketimpangan beban layanan antar daerah.'
                f'</div>',
                unsafe_allow_html=True,
            )

        with st.container(border=True):
            st.markdown('<span class="chart-border-anchor"></span>', unsafe_allow_html=True)
            dominan_adm = "Kabupaten" if kab_pct >= kota_pct else "Kota"
            dominan_adm_pct = max(kab_pct, kota_pct)
            st.markdown(
                f'<div class="section-title">3. Proporsi Administrasi: Wilayah {dominan_adm} Mendominasi {dominan_adm_pct:.1f}% Kapasitas</div>',
                unsafe_allow_html=True,
            )
            df_kk = pd.DataFrame({
                "Klasifikasi": ["Kabupaten", "Kota"],
                "Jumlah": [kab_val, kota_val],
            })
            fig_donut = px.pie(
                df_kk,
                values="Jumlah",
                names="Klasifikasi",
                hole=0.58,
                color="Klasifikasi",
                color_discrete_map=KLASIFIKASI_DONUT_MAP,
            )
            fig_donut.update_traces(
                textinfo="percent+label",
                textfont=dict(color="#0F172A", size=11),
                pull=[0.04, 0],
            )
            style_plotly_chart(fig_donut, height=185, margin_t=6)
            st.plotly_chart(fig_donut, use_container_width=True, key="donut_kab_kota")

            rasio_kab_kota = (kab_val / kota_val) if kota_val > 0 else 0.0
            st.markdown(
                f'<div class="chart-takeaway">'
                f'<b>Temuan Utama:</b> Kabupaten menghimpun <b>{kab_val:,.0f}</b> SDM ({kab_pct:.1f}%) berbanding Kota sebanyak <b>{kota_val:,.0f}</b> SDM ({kota_pct:.1f}%).<br>'
                f'<b>Makna Data:</b> Kapasitas SDM di wilayah Kabupaten mencapai <b>{rasio_kab_kota:.1f}x lipat</b> wilayah Kota sejalan dengan komposisi 18 Kabupaten berbanding 9 Kota.'
                f'</div>',
                unsafe_allow_html=True,
            )

with tab_tren:
    if len(per_tahun_active) > 1:
        with st.container(border=True):
            st.markdown('<span class="chart-border-anchor"></span>', unsafe_allow_html=True)
            thn_puncak = int(per_tahun_active.loc[per_tahun_active["jumlah"].idxmax(), "tahun"])
            val_puncak = per_tahun_active["jumlah"].max()
            thn_terendah = int(per_tahun_active.loc[per_tahun_active["jumlah"].idxmin(), "tahun"])
            val_terendah = per_tahun_active["jumlah"].min()
            arah_tren = "meningkat" if growth_pct >= 0 else "menurun"

            st.markdown(
                f'<div class="section-title">4. Tren Pertumbuhan Tahunan: Kapasitas SDM {arah_tren.title()} {growth_str} &amp; Memuncak di {thn_puncak}</div>',
                unsafe_allow_html=True,
            )
            st.markdown(
                '<div class="section-desc">Perkembangan total tenaga medis dan kesehatan di Puskesmas sepanjang periode terpilih.</div>',
                unsafe_allow_html=True,
            )

            fig_trend = px.area(
                per_tahun_active,
                x="tahun",
                y="jumlah",
                markers=True,
                text="jumlah",
                color_discrete_sequence=["#0284C7"],
                labels={"tahun": "Tahun", "jumlah": "Jumlah SDM"},
            )
            fig_trend.update_traces(
                texttemplate="%{text:,.0f}",
                textposition="top center",
                textfont=dict(color="#0F172A", size=11),
                line=dict(width=3),
            )
            fig_trend.update_xaxes(type="category")
            style_plotly_chart(fig_trend, height=340, margin_t=28)
            st.plotly_chart(fig_trend, use_container_width=True, key="line_trend_tahun")

            st.markdown(
                f'<div class="chart-takeaway">'
                f'<b>Temuan Utama:</b> Total SDM {arah_tren} sebesar <b>{growth_str}</b> ({growth_sub}), dengan titik tertinggi pada <b>{thn_puncak}</b> ({val_puncak:,.0f} orang) dan terendah pada <b>{thn_terendah}</b> ({val_terendah:,.0f} orang).<br>'
                f'<b>Makna Data:</b> Fluktuasi antar tahun mencerminkan dinamika rekrutmen, redistribusi tenaga kesehatan Puskesmas, serta pemutakhiran pencatatan data daerah.'
                f'</div>',
                unsafe_allow_html=True,
            )

        with st.container(border=True):
            st.markdown('<span class="chart-border-anchor"></span>', unsafe_allow_html=True)
            st.markdown(
                f'<div class="section-title">5. Dinamika Antar Profesi: {row_k["kategori"].title()} Konsisten Memimpin Komposisi Tahunan</div>',
                unsafe_allow_html=True,
            )
            st.markdown(
                '<div class="section-desc">Tekan tombol Play (▶) di kiri bawah grafik untuk mengamati perubahan komposisi tiap kategori dari tahun ke tahun.</div>',
                unsafe_allow_html=True,
            )

            df_anim = (
                df_active.groupby(["tahun", "kategori"], as_index=False)["jumlah"]
                .sum()
                .sort_values(["tahun", "jumlah"], ascending=[True, False])
            )
            fig_anim = px.bar(
                df_anim,
                x="kategori",
                y="jumlah",
                color="kategori",
                animation_frame="tahun",
                text="jumlah",
                color_discrete_sequence=MEDICAL_PALETTE,
                range_y=[0, max(10, df_anim["jumlah"].max() * 1.18)],
                labels={"kategori": "", "jumlah": "Jumlah SDM"},
            )
            fig_anim.update_traces(
                texttemplate="%{text:,.0f}",
                textposition="outside",
                textfont=dict(color="#0F172A", size=11),
            )
            fig_anim.update_layout(showlegend=False)
            style_plotly_chart(fig_anim, height=390, margin_t=20)
            st.plotly_chart(fig_anim, use_container_width=True, key="anim_bar_tahun")

            st.markdown(
                f'<div class="chart-takeaway">'
                f'<b>Temuan Utama:</b> Urutan peringkat kategori profesi relatif tidak berubah sepanjang {periode_str}, dengan kelompok teratas dipimpin oleh <b>{top3_kat_text}</b>.<br>'
                f'<b>Makna Data:</b> Stabilitas hierarki ini menunjukkan bahwa layanan Puskesmas di Jawa Barat secara struktural bertumpu pada tenaga keperawatan dan kebidanan.'
                f'</div>',
                unsafe_allow_html=True,
            )
    else:
        st.info("Pilih minimal 2 tahun pada filter sidebar untuk menampilkan grafik tren dan animasi perkembangan tahunan.")

with tab_hierarki:
    c_tree, c_cat = st.columns([1.2, 1])

    with c_tree:
        with st.container(border=True):
            st.markdown('<span class="chart-border-anchor"></span>', unsafe_allow_html=True)
            dom_kat_name = per_kat_rank.iloc[0]["kategori"]
            dom_kat_pct = per_kat_rank.iloc[0]["share_pct"]
            top2_kat_share = per_kat_rank.head(2)["share_pct"].sum()
            st.markdown(
                f'<div class="section-title">6. Treemap Hierarki: {dom_kat_name.title()} Kuasai {dom_kat_pct:.1f}% Pangsa SDM Kesehatan</div>',
                unsafe_allow_html=True,
            )
            st.markdown(
                '<div class="section-desc">Luas area menunjukkan proporsi masing-masing kategori terhadap total SDM kesehatan aktif.</div>',
                unsafe_allow_html=True,
            )

            fig_tree = px.treemap(
                per_kat_rank,
                path=[px.Constant("Jawa Barat"), "kategori"],
                values="jumlah",
                color="jumlah",
                color_continuous_scale="Blues",
            )
            fig_tree.update_traces(textinfo="label+value+percent root")
            fig_tree.update_layout(coloraxis_showscale=False)
            style_plotly_chart(fig_tree, height=400, margin_t=12)
            st.plotly_chart(fig_tree, use_container_width=True, key="treemap_kat")

            st.markdown(
                f'<div class="chart-takeaway">'
                f'<b>Temuan Utama:</b> Tiga kategori teratas adalah <b>{top3_kat_text}</b>, dan dua profesi terbesar saja sudah mencakup <b>{top2_kat_share:.1f}%</b> dari seluruh SDM.<br>'
                f'<b>Makna Data:</b> Struktur ketenagaan Puskesmas sangat mengerucut pada layanan kesehatan ibu-anak dan keperawatan umum dibandingkan tenaga medis maupun teknis.'
                f'</div>',
                unsafe_allow_html=True,
            )

    with c_cat:
        with st.container(border=True):
            st.markdown('<span class="chart-border-anchor"></span>', unsafe_allow_html=True)
            top_kat_val = per_kat_rank.iloc[0]["jumlah"]
            bot_kat_name = per_kat_rank.iloc[-1]["kategori"]
            bot_kat_val = per_kat_rank.iloc[-1]["jumlah"]
            rasio_kat = (top_kat_val / bot_kat_val) if bot_kat_val > 0 else 0.0

            st.markdown(
                f'<div class="section-title">7. Peringkat Profesi: Volume {dom_kat_name.title()} Mencapai {rasio_kat:.1f}x {bot_kat_name.title()}</div>',
                unsafe_allow_html=True,
            )
            st.markdown(
                '<div class="section-desc">Klik batang profesi untuk memfokuskan seluruh dashboard pada kategori tersebut.</div>',
                unsafe_allow_html=True,
            )

            df_kat_sorted = per_kat_rank.sort_values("jumlah", ascending=True)
            fig_bar_kat = px.bar(
                df_kat_sorted,
                x="jumlah",
                y="kategori",
                orientation="h",
                text="jumlah",
                color="kategori",
                color_discrete_sequence=MEDICAL_PALETTE,
                labels={"jumlah": "Jumlah SDM", "kategori": ""},
            )
            fig_bar_kat.update_traces(
                texttemplate="%{text:,.0f}",
                textposition="outside",
                textfont=dict(color="#0F172A", size=11),
                cliponaxis=False,
            )
            fig_bar_kat.update_layout(showlegend=False)
            style_plotly_chart(fig_bar_kat, height=400, margin_t=12)
            bar_kat_ev = plotly_clickable(fig_bar_kat, key="bar_kat_rank")
            pt_bk = extract_selected_point(bar_kat_ev)
            if pt_bk and pt_bk != st.session_state.get("_last_bar_kat_click"):
                st.session_state["_last_bar_kat_click"] = pt_bk
                k_sel = pt_bk.get("y")
                if k_sel in kategori_dropdown_opts:
                    st.session_state["fokus_kategori"] = k_sel
                    st.rerun()

            st.markdown(
                f'<div class="chart-takeaway">'
                f'<b>Temuan Utama:</b> <b>{dom_kat_name}</b> berada di puncak dengan <b>{top_kat_val:,.0f}</b> orang, terpaut jauh dari <b>{bot_kat_name}</b> ({bot_kat_val:,.0f} orang).<br>'
                f'<b>Makna Data:</b> Kesenjangan volume ini wajar secara operasional karena rasio kebutuhan perawat/bidan per Puskesmas jauh lebih banyak daripada tenaga spesialis/teknis tertentu.'
                f'</div>',
                unsafe_allow_html=True,
            )

    c_heat, c_box = st.columns([1.15, 1])

    with c_heat:
        with st.container(border=True):
            st.markdown('<span class="chart-border-anchor"></span>', unsafe_allow_html=True)
            top10_names = per_wilayah_rank.head(10)["wilayah_ringkas"].tolist()
            df_heat_source = df_active[df_active["wilayah_ringkas"].isin(top10_names)]

            if df_heat_source.empty:
                df_heat_source = df_active.copy()

            df_heat_raw = (
                df_heat_source.groupby(["wilayah_ringkas", "kategori"], as_index=False)["jumlah"]
                .sum()
            )

            if not df_heat_raw.empty:
                max_cell = df_heat_raw.loc[df_heat_raw["jumlah"].idxmax()]
                label_fokus_heat = (
                    "10 wilayah teratas"
                    if aktif_wil == "Semua Wilayah"
                    else f"wilayah terpilih ({aktif_wil})"
                )

                st.markdown(
                    f'<div class="section-title">8. Heatmap Matriks: Kepadatan Tertinggi di {max_cell["wilayah_ringkas"]} ({max_cell["kategori"].title()}: {max_cell["jumlah"]:,.0f})</div>',
                    unsafe_allow_html=True,
                )
                st.markdown(
                    f'<div class="section-desc">Intensitas warna biru menunjukkan konsentrasi SDM pada irisan {label_fokus_heat} dan kategori profesi.</div>',
                    unsafe_allow_html=True,
                )

                df_heat = df_heat_raw.pivot_table(
                    index="wilayah_ringkas", columns="kategori", values="jumlah", aggfunc="sum", fill_value=0
                )
                fig_heat = px.imshow(
                    df_heat,
                    text_auto=",.0f",
                    aspect="auto",
                    color_continuous_scale="Blues",
                    labels=dict(x="", y="", color="Jumlah SDM"),
                )
                style_plotly_chart(fig_heat, height=390, margin_t=12)
                st.plotly_chart(fig_heat, use_container_width=True, key="heatmap_wil_kat")

                st.markdown(
                    f'<div class="chart-takeaway">'
                    f'<b>Temuan Utama:</b> Titik konsentrasi tertinggi pada matriks berada di irisan <b>{max_cell["wilayah_ringkas"]} × {max_cell["kategori"]}</b> sebanyak <b>{max_cell["jumlah"]:,.0f}</b> orang.<br>'
                    f'<b>Makna Data:</b> Pola blok warna gelap secara horizontal pada kabupaten besar menunjukkan penambahan kapasitas SDM terjadi serentak pada profesi lini depan, bukan hanya satu profesi.'
                    f'</div>',
                    unsafe_allow_html=True,
                )
            else:
                st.info("Data matriks tidak tersedia untuk kombinasi filter saat ini.")

    with c_box:
        with st.container(border=True):
            st.markdown('<span class="chart-border-anchor"></span>', unsafe_allow_html=True)
            df_box = (
                df_active.groupby(["wilayah_ringkas", "kategori"], as_index=False)["jumlah"]
                .sum()
            )
            if not df_box.empty:
                med_by_kat = df_box.groupby("kategori")["jumlah"].median().sort_values(ascending=False)
                top_med_kat = med_by_kat.index[0]
                top_med_val = med_by_kat.iloc[0]

                st.markdown(
                    f'<div class="section-title">9. Box Plot Distribusi: {top_med_kat.title()} Memiliki Median Tertinggi ({top_med_val:,.0f} SDM/Wilayah)</div>',
                    unsafe_allow_html=True,
                )
                st.markdown(
                    '<div class="section-desc">Menampilkan nilai median, rentang antarkuartil (IQR), serta pencilan (outlier) distribusi SDM antar kabupaten/kota.</div>',
                    unsafe_allow_html=True,
                )

                fig_box = px.box(
                    df_box,
                    x="kategori",
                    y="jumlah",
                    color="kategori",
                    points="outliers",
                    color_discrete_sequence=MEDICAL_PALETTE,
                    labels={"kategori": "", "jumlah": "Jumlah SDM"},
                )
                fig_box.update_layout(showlegend=False)
                style_plotly_chart(fig_box, height=390, margin_t=12)
                st.plotly_chart(fig_box, use_container_width=True, key="boxplot_dist_kat")

                st.markdown(
                    f'<div class="chart-takeaway">'
                    f'<b>Temuan Utama:</b> Profesi <b>{top_med_kat}</b> mencatat nilai tengah (median) tertinggi sebesar <b>{top_med_val:,.0f}</b> orang per daerah dengan rentang kotak (IQR) terlebar.<br>'
                    f'<b>Makna Data:</b> Kotak yang lebar serta kemunculan titik outlier di bagian atas menandakan disparitas jumlah tenaga kesehatan antar daerah masih tinggi pada profesi utama.'
                    f'</div>',
                    unsafe_allow_html=True,
                )
            else:
                st.info("Data distribusi tidak tersedia untuk kombinasi filter saat ini.")

with tab_data:
    with st.container(border=True):
        st.markdown('<span class="chart-border-anchor"></span>', unsafe_allow_html=True)
        st.markdown('<div class="section-title">Eksplorasi Data Terfilter &amp; Unduhan</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-desc">Tabel berikut menyesuaikan secara otomatis dengan seluruh filter sidebar dan pilihan fokus aktif.</div>', unsafe_allow_html=True)

        tampil_df = (
            df_active[["tahun", "nama_kabupaten_kota", "tipe_wilayah", "kategori", "jumlah"]]
            .sort_values(["tahun", "jumlah"], ascending=[False, False])
            .reset_index(drop=True)
        )

        st.dataframe(
            tampil_df,
            use_container_width=True,
            height=400,
            hide_index=True,
            column_config={
                "tahun": st.column_config.NumberColumn("Tahun", format="%d"),
                "nama_kabupaten_kota": st.column_config.TextColumn("Kabupaten / Kota"),
                "tipe_wilayah": st.column_config.TextColumn("Tipe Wilayah"),
                "kategori": st.column_config.TextColumn("Kategori Profesi"),
                "jumlah": st.column_config.NumberColumn("Jumlah SDM", format="%,.0f"),
            },
        )

        csv_bytes = tampil_df.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="⬇️ Unduh Dataset Terfilter (.CSV)",
            data=csv_bytes,
            file_name=f"sdm_kesehatan_jabar_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv",
        )

# ==========================================
# RINGKASAN EKSEKUTIF & 4 PERTANYAAN ANALITIS SEKTOR KESEHATAN
# ==========================================
st.markdown(
    f'<div class="dashboard-desc-card">'
    f'<div class="dashboard-desc-header">'
    f'<div class="dashboard-desc-title">📘 Jawaban 4 Pertanyaan Analitis Bisnis &amp; Temuan Utama SDM Kesehatan Jawa Barat</div>'
    f'<span class="dashboard-desc-chip">Periode {periode_str} • {konteks_label}</span>'
    f'</div>'
    f'<p class="dashboard-desc-text">'
    f'Sepanjang periode <b style="display:inline;">{periode_str}</b> pada konteks aktif (<b style="display:inline;">{konteks_label}</b>), '
    f'total tenaga medis dan kesehatan di Puskesmas Jawa Barat tercatat sebanyak <b style="display:inline;">{total_active:,.0f} orang</b> '
    f'dengan pertumbuhan <b style="display:inline;">{growth_str}</b>.'
    f'</p>'
    f'<div class="dashboard-desc-grid">'
    f'<div class="desc-mini-box"><b>Q1. Wilayah mana yang memiliki konsentrasi SDM kesehatan tertinggi?</b>'
    f'Wilayah tertinggi/terpilih saat ini adalah <span class="desc-pill-val" style="display:inline;">{row_w["wilayah_ringkas"]}</span> '
    f'(<b style="display:inline; color:#0F172A;">{row_w["jumlah"]:,.0f}</b> orang, <b style="display:inline; color:#0F172A;">{row_w["share_pct"]:.1f}%</b>). Lihat tab <i>Peta &amp; Peringkat Wilayah</i>.</div>'
    f'<div class="desc-mini-box"><b>Q2. Bagaimana tren pertumbuhan SDM Puskesmas sepanjang tahun?</b>'
    f'Pertumbuhan periode {periode_str} mencapai <span class="desc-pill-val" style="display:inline;">{growth_str}</span> '
    f'({growth_sub}). Lihat tab <i>Tren Tahunan</i>.</div>'
    f'<div class="desc-mini-box"><b>Q3. Kategori profesi apa yang paling mendominasi layanan Puskesmas?</b>'
    f'Profesi dominan/terpilih adalah <span class="desc-pill-val" style="display:inline;">{row_k["kategori"]}</span> '
    f'(<b style="display:inline; color:#0F172A;">{row_k["jumlah"]:,.0f}</b> orang, <b style="display:inline; color:#0F172A;">{row_k["share_pct"]:.1f}%</b>). Lihat tab <i>Hierarki, Heatmap &amp; Distribusi</i>.</div>'
    f'<div class="desc-mini-box"><b>Q4. Bagaimana perbandingan kapasitas SDM antara wilayah Kabupaten dan Kota?</b>'
    f'Kabupaten menghimpun <span class="desc-pill-val" style="display:inline;">{kab_pct:.1f}%</span> (<b style="display:inline; color:#0F172A;">{kab_val:,.0f}</b> orang) dibanding '
    f'Kota <span class="desc-pill-val" style="display:inline;">{kota_pct:.1f}%</span> (<b style="display:inline; color:#0F172A;">{kota_val:,.0f}</b> orang).</div>'
    f'</div>'
    f'</div>'
    f'<div class="academic-footer">'
    f'Mata Kuliah Visualisasi Data dan Informasi • Sektor Kesehatan<br>'
    f'Sumber Data: Open Data Jawa Barat • Visualisasi Data Interaktif (Streamlit &amp; Plotly)'
    f'</div>',
    unsafe_allow_html=True,
)