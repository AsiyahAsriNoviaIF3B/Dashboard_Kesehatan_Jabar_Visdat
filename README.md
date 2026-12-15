# 🩺 Dashboard Analisis SDM Kesehatan Provinsi Jawa Barat (2020–2025)

Dashboard analitik interaktif berbasis **Streamlit** dan **Plotly** untuk mengeksplorasi data Sumber Daya Manusia (SDM) Kesehatan di Puskesmas pada 27 Kabupaten/Kota Provinsi Jawa Barat. Dirancang untuk menjawab 4 pertanyaan analitis bisnis utama terkait sebaran wilayah, tren pertumbuhan tahunan, dominasi kategori profesi, serta perbandingan kapasitas antara Kabupaten dan Kota.

🌐 **Tautan Aplikasi Publik (Live Demo):** `https://sdm-kesehatan-jabar.streamlit.app` *(ganti dengan URL Streamlit Cloud Anda setelah deploy)*

---

## ✨ Fitur Utama

- **Sinkronisasi Interaktif (*Single Source of Truth*):** Klik langsung pada titik peta, grafik batang, atau pilih melalui *dropdown* kartu KPI untuk menyinkronkan seluruh angka, grafik, dan ringkasan secara otomatis.
- **Filter Global Dinamis (5 Kontrol):** Filter berdasarkan rentang tahun (2020–2025), klasifikasi administratif (Kabupaten vs Kota), wilayah spesifik, 9 kategori profesi tenaga kesehatan, serta fokus interaktif per wilayah/profesi.
- **8 Jenis Visualisasi Multi-Perspektif:**
  - **🗺️ Peta & Peringkat Wilayah:** *Scatter Map* geospasial 27 kabupaten/kota, *Horizontal Bar* Top 10 wilayah, dan *Donut Chart* proporsi Kabupaten vs Kota.
  - **📈 Tren Tahunan:** *Area Time-Series Chart* pergerakan tahunan dan *Animated Bar Chart* dinamika antar profesi.
  - **🧬 Hierarki, Heatmap & Distribusi:** *Treemap* komposisi profesi, *Horizontal Bar* peringkat kategori, *Heatmap* matriks kepadatan wilayah-profesi, dan *Box Plot* sebaran statistik.
  - **📄 Tabel & Ekspor Data:** Eksplorasi tabel terfilter dengan dukungan unduh **CSV** (serta dukungan modul ekspor **Excel** & **MySQL**).

---

## 📁 Struktur Repositori

```text
Dashboard_Kesehatan_Jabar/
├── app.py                            # Aplikasi utama dashboard interaktif Streamlit
├── theme.py                          # Modul tema kustom (palet warna medis, tipografi & CSS)
├── requirements.txt                  # Daftar dependensi pustaka Python
├── README.md                         # Dokumentasi proyek & sitasi dataset resmi
├── DATA/
│   └── tenaga_kesehatan_bersih.csv   # Dataset bersih hasil data wrangling (2020–2025)
└── assets/
    └── logo_jabar.png                # Aset identitas visual Provinsi Jawa Barat