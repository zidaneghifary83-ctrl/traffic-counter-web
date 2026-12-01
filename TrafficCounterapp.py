import streamlit as st
import pandas as pd
from datetime import datetime
import time
import base64
from pathlib import Path

st.set_page_config(
    page_title="Traffic Counter - Teknik Sipil",
    page_icon="🚦",
    layout="wide",
    initial_sidebar_state="expanded"
)

def get_base64_of_bin_file(bin_file):
    with open(bin_file, "rb") as f:
        return base64.b64encode(f.read()).decode()

def apply_comic_theme(bg_image_name="bg_comic.jpg"):
    bg_css = """
        background-color: #f4f7fb;
        background-image: radial-gradient(#cbd5e1 1.2px, transparent 1.2px);
        background-size: 18px 18px;
    """
    img_path = Path(__file__).parent / bg_image_name
    if img_path.exists():
        bin_str = get_base64_of_bin_file(img_path)
        bg_css = f"""
            background-image:
                linear-gradient(rgba(244, 247, 251, 0.88), rgba(244, 247, 251, 0.88)),
                url("data:image/jpeg;base64,{bin_str}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
        """

    st.markdown(f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Bangers&family=Chakra+Petch:wght@600;700&family=Plus+Jakarta+Sans:wght@400;600;700;800&display=swap');

    html, body, [class*="css"] {{
        font-family: 'Plus Jakarta Sans', sans-serif;
    }}

    .stApp {{
        {bg_css}
        color: #0f172a;
    }}

    section[data-testid="stSidebar"] {{
        background-color: rgba(238, 244, 255, 0.96);
        border-right: 3px solid #0f172a;
    }}

    .hero-banner {{
        background: linear-gradient(120deg, #1d4ed8 0%, #0284c7 60%, #facc15 100%);
        border: 3px solid #0f172a;
        border-radius: 14px;
        padding: 18px 22px;
        box-shadow: 5px 5px 0px #0f172a;
        margin-bottom: 14px;
        color: #ffffff;
    }}

    .hero-badge {{
        display: inline-block;
        font-family: 'Chakra Petch', sans-serif;
        background-color: #facc15;
        color: #0f172a;
        font-weight: 700;
        font-size: 0.75rem;
        text-transform: uppercase;
        letter-spacing: 0.8px;
        padding: 3px 10px;
        border: 2px solid #0f172a;
        border-radius: 6px;
        margin-bottom: 6px;
    }}

    .hero-title {{
        font-family: 'Bangers', cursive;
        font-size: 2.5rem;
        letter-spacing: 1.5px;
        text-shadow: 2px 2px 0px #0f172a;
        margin: 0;
        line-height: 1.15;
    }}

    .hero-sub {{
        font-size: 0.88rem;
        font-weight: 600;
        color: #f8fafc;
        background-color: rgba(15, 23, 42, 0.78);
        border: 2px solid #0f172a;
        border-radius: 8px;
        padding: 6px 12px;
        margin-top: 10px;
        display: inline-block;
    }}

    .section-tag {{
        display: inline-block;
        font-family: 'Chakra Petch', sans-serif;
        background-color: #facc15;
        color: #0f172a;
        font-weight: 700;
        font-size: 1.08rem;
        padding: 5px 14px;
        border: 2.5px solid #0f172a;
        border-radius: 8px;
        box-shadow: 3px 3px 0px #0f172a;
        margin-top: 10px;
        margin-bottom: 12px;
    }}

    .metric-card {{
        background-color: rgba(255, 255, 255, 0.94);
        border: 2.5px solid #0f172a;
        border-radius: 12px;
        padding: 15px 16px;
        box-shadow: 4px 4px 0px #0f172a;
        margin-bottom: 12px;
    }}

    .metric-card.motor {{ border-top: 6px solid #0284c7; }}
    .metric-card.mobil {{ border-top: 6px solid #16a34a; }}
    .metric-card.truk {{ border-top: 6px solid #eab308; }}
    .metric-card.total {{ background-color: #1e3a8a; color: #ffffff; border-top: 6px solid #facc15; }}
    .metric-card.smp {{ background-color: #065f46; color: #ffffff; border-top: 6px solid #4ade80; }}
    .metric-card.dj-aman {{ background-color: #0f766e; color: #ffffff; border-top: 6px solid #5eead4; }}
    .metric-card.dj-waspada {{ background-color: #facc15; color: #0f172a; border-top: 6px solid #b45309; }}
    .metric-card.dj-jenuh {{ background-color: #dc2626; color: #ffffff; border-top: 6px solid #fecaca; }}

    .metric-title {{
        font-family: 'Chakra Petch', sans-serif;
        font-size: 0.76rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        color: #475569;
        margin-bottom: 4px;
    }}

    .metric-card.total .metric-title,
    .metric-card.smp .metric-title,
    .metric-card.dj-aman .metric-title,
    .metric-card.dj-jenuh .metric-title {{
        color: #f1f5f9;
    }}

    .metric-card.dj-waspada .metric-title {{
        color: #0f172a;
    }}

    .metric-value {{
        font-family: 'Chakra Petch', sans-serif;
        font-size: 1.85rem;
        font-weight: 700;
        color: #0f172a;
        line-height: 1.1;
    }}

    .metric-card.total .metric-value,
    .metric-card.smp .metric-value,
    .metric-card.dj-aman .metric-value,
    .metric-card.dj-jenuh .metric-value {{
        color: #ffffff;
    }}

    .metric-card.dj-waspada .metric-value {{
        color: #0f172a;
    }}

    .metric-sub {{
        font-size: 0.75rem;
        font-weight: 600;
        color: #475569;
        margin-top: 6px;
    }}

    .metric-card.total .metric-sub,
    .metric-card.smp .metric-sub,
    .metric-card.dj-aman .metric-sub,
    .metric-card.dj-jenuh .metric-sub {{
        color: #e2e8f0;
    }}

    .metric-card.dj-waspada .metric-sub {{
        color: #1e293b;
    }}

    div.stButton > button {{
        font-family: 'Chakra Petch', sans-serif;
        height: 3.3rem;
        font-size: 0.98rem;
        font-weight: 700;
        border: 2.5px solid #0f172a !important;
        border-radius: 10px !important;
        box-shadow: 3px 3px 0px #0f172a !important;
    }}

    div.stButton > button[kind="primary"] {{
        background-color: #2563eb !important;
        color: #ffffff !important;
    }}
    </style>
    """, unsafe_allow_html=True)

apply_comic_theme("bg_comic.jpg")

# --- INISIALISASI STATE DATA ---
if "counts" not in st.session_state:
    st.session_state.counts = {"Sepeda Motor": 0, "Mobil Penumpang": 0, "Truk / Bus": 0}
if "history" not in st.session_state:
    st.session_state.history = []
if "survey_start_time" not in st.session_state:
    st.session_state.survey_start_time = None
if "interval_minutes" not in st.session_state:
    st.session_state.interval_minutes = 15
if "last_alert_slot" not in st.session_state:
    st.session_state.last_alert_slot = 0
if "last_action_msg" not in st.session_state:
    st.session_state.last_action_msg = "Belum ada kendaraan dicatat."

EMP_PRESETS = {
    "Standar Umum / Perkotaan (Bawaan)": (0.25, 1.00, 1.20),
    "Jalan Perkotaan Terbagi (2-Lajur/Arah)": (0.20, 1.00, 1.20),
    "Jalan Perkotaan Tak Terbagi": (0.40, 1.00, 1.30),
    "Atur Manual Sendiri": None,
}

KELAS_HAMBATAN_SAMPING = [
    "Sangat Rendah (SR)",
    "Rendah (R)",
    "Sedang (S)",
    "Tinggi (T)",
    "Sangat Tinggi (ST)",
]

def klasifikasi_dj(dj_val):
    if dj_val < 0.75:
        return "dj-aman", "Lancar / Stabil (DJ < 0,75)"
    elif dj_val <= 0.85:
        return "dj-waspada", "Mendekati Kapasitas (0,75–0,85)"
    else:
        return "dj-jenuh", "Padat / Jenuh (DJ > 0,85)"

# --- PANEL SAMPING: LOKASI, HAMBATAN SAMPING, EMP, KAPASITAS, PEWAKTU & KONTROL ---
with st.sidebar:
    st.header("📍 Detail Lokasi & Lingkungan")
    ruas_jalan = st.text_input("Nama Ruas Jalan", placeholder="Contoh: Jl. Pemuda Magelang")
    arah_arus = st.selectbox(
        "Arah / Lajur Pergerakan",
        [
            "Utara → Selatan",
            "Selatan → Utara",
            "Timur → Barat",
            "Barat → Timur",
            "Masuk Simpang / Lajur Kiri",
            "Keluar Simpang / Lajur Kanan",
        ]
    )
    hambatan_samping = st.selectbox(
        "Hambatan Samping (PKJI 2023)",
        KELAS_HAMBATAN_SAMPING,
        index=2,
        help="Kelas hambatan samping (pejalan kaki, parkir/berhenti, keluar-masuk kendaraan, kendaraan lambat)."
    )
    surveyor = st.text_input("Nama Petugas Survei", placeholder="Masukkan nama...")

    st.divider()
    st.subheader("📐 Pilihan & Faktor EMP (PKJI 2023)")
    preset_pilihan = st.selectbox("Pilih Profil EMP", list(EMP_PRESETS.keys()))
    if EMP_PRESETS[preset_pilihan] is not None:
        p_sm, p_mp, p_ks = EMP_PRESETS[preset_pilihan]
        emp_sm = st.number_input("EMP Sepeda Motor (SM)", min_value=0.05, max_value=3.0, value=float(p_sm), step=0.05)
        emp_mp = st.number_input("EMP Mobil Penumpang (MP)", min_value=0.5, max_value=4.0, value=float(p_mp), step=0.05)
        emp_ks = st.number_input("EMP Kendaraan Sedang / Truk & Bus (KS)", min_value=1.0, max_value=6.0, value=float(p_ks), step=0.05)
    else:
        emp_sm = st.number_input("EMP Sepeda Motor (SM)", min_value=0.05, max_value=3.0, value=0.25, step=0.05)
        emp_mp = st.number_input("EMP Mobil Penumpang (MP)", min_value=0.5, max_value=4.0, value=1.00, step=0.05)
        emp_ks = st.number_input("EMP Kendaraan Sedang / Truk & Bus (KS)", min_value=1.0, max_value=6.0, value=1.20, step=0.05)

    st.divider()
    st.subheader("🚦 Kapasitas (C) & Derajat Kejenuhan (DJ)")
    mode_kapasitas = st.radio(
        "Sumber Kapasitas Jalan (C):",
        ["Isi Langsung (SMP/jam)", "Kalkulator Cepat PKJI (C0 × FC)"],
        index=0
    )

    if mode_kapasitas == "Kalkulator Cepat PKJI (C0 × FC)":
        c0_val = st.number_input("Kapasitas Dasar, C0 (SMP/jam)", min_value=500.0, max_value=10000.0, value=2900.0, step=50.0)
        fc_lj = st.number_input("FCLJ (Penyesuaian Lebar Jalur/Lajur)", min_value=0.50, max_value=1.50, value=1.00, step=0.01)
        fc_pa = st.number_input("FCPA (Penyesuaian Pemisahan Arah)", min_value=0.50, max_value=1.50, value=1.00, step=0.01)
        fc_hs = st.number_input("FCHS (Penyesuaian Hambatan Samping)", min_value=0.50, max_value=1.50, value=0.92, step=0.01)
        fc_uk = st.number_input("FCUK (Penyesuaian Ukuran Kota)", min_value=0.50, max_value=1.50, value=0.94, step=0.01)
        kapasitas_c = c0_val * fc_lj * fc_pa * fc_hs * fc_uk
        st.caption(f"Kapasitas terhitung: **{kapasitas_c:,.1f} SMP/jam**")
    else:
        kapasitas_c = st.number_input(
            "Kapasitas Jalan, C (SMP/jam)",
            min_value=100.0,
            max_value=25000.0,
            value=2500.0,
            step=50.0,
            help="Masukkan kapasitas jalan (C) dalam satuan SMP/jam."
        )

    metode_q_jam = st.radio(
        "Dasar konversi arus ke SMP/jam (Q):",
        ["Berdasarkan durasi interval (menit)", "Isi durasi survei manual (menit)"],
        index=0
    )
    durasi_survei_menit = (
        st.number_input("Durasi pencatatan (menit)", min_value=1.0, max_value=1440.0, value=15.0, step=1.0)
        if metode_q_jam == "Isi durasi survei manual (menit)"
        else None
    )

    st.divider()
    st.subheader("⏱️ Pewaktu & Interval Survei")
    interval_opt = st.selectbox("Interval Rekap (menit)", [5, 10, 15, 30, 60], index=2)
    st.session_state.interval_minutes = interval_opt

    col_t1, col_t2 = st.columns(2)
    with col_t1:
        if st.button("▶️ Mulai Waktu", use_container_width=True):
            st.session_state.survey_start_time = time.time()
            st.session_state.last_alert_slot = 0
            st.toast("Pewaktu survei dimulai!", icon="⏱️")
            st.rerun()
    with col_t2:
        if st.button("⏹️ Hentikan Waktu", use_container_width=True):
            st.session_state.survey_start_time = None
            st.toast("Pewaktu dihentikan.", icon="⏹️")
            st.rerun()

    durasi_timer_str = "Tidak aktif"
    if st.session_state.survey_start_time is not None:
        elapsed_sec = int(time.time() - st.session_state.survey_start_time)
        mins, secs = divmod(elapsed_sec, 60)
        hrs, mins = divmod(mins, 60)
        durasi_timer_str = f"{hrs:02d}:{mins:02d}:{secs:02d}"
        st.info(f"⏳ Durasi: **{durasi_timer_str}** | Interval: **{interval_opt} mnt**")

        current_slot = elapsed_sec // (interval_opt * 60)
        if current_slot > st.session_state.last_alert_slot and current_slot > 0:
            st.session_state.last_alert_slot = current_slot
            st.toast(f"Batas interval ke-{current_slot} ({current_slot * interval_opt} menit) tercapai!", icon="🔔")

    st.divider()
    st.subheader("📂 Unggah & Gabungkan Data CSV")
    uploaded_csv = st.file_uploader("Pilih file .CSV hasil survei", type=["csv"])
    if uploaded_csv is not None:
        if st.button("➕ Gabungkan ke Sesi Aktif", use_container_width=True):
            try:
                df_up = pd.read_csv(uploaded_csv)
                required_cols = {"Waktu", "Kendaraan"}
                if required_cols.issubset(df_up.columns):
                    added_rows = 0
                    peta_nama_lama = {
                        "Mobil Pribadi": "Mobil Penumpang",
                        "Sepeda Motor": "Sepeda Motor",
                        "Mobil Penumpang": "Mobil Penumpang",
                        "Truk / Bus": "Truk / Bus",
                    }
                    for _, row in df_up.iterrows():
                        jenis_mentah = str(row.get("Kendaraan"))
                        jenis_v = peta_nama_lama.get(jenis_mentah)
                        if jenis_v in st.session_state.counts:
                            emp_default = {"Sepeda Motor": emp_sm, "Mobil Penumpang": emp_mp, "Truk / Bus": emp_ks}[jenis_v]
                            st.session_state.counts[jenis_v] += 1
                            st.session_state.history.append({
                                "Waktu": str(row.get("Waktu")),
                                "Ruas Jalan": str(row.get("Ruas Jalan", ruas_jalan if ruas_jalan else "-")),
                                "Arah": str(row.get("Arah", arah_arus)),
                                "Hambatan Samping": str(row.get("Hambatan Samping", hambatan_samping)),
                                "Petugas Survei": str(row.get("Petugas Survei", row.get("Surveyor", surveyor if surveyor else "-"))),
                                "Kendaraan": jenis_v,
                                "EMP": float(row.get("EMP", emp_default))
                            })
                            added_rows += 1
                    st.session_state.last_action_msg = f"Menggabungkan {added_rows} baris dari CSV."
                    st.toast(f"Berhasil menggabungkan {added_rows} baris data!", icon="✅")
                    st.rerun()
                else:
                    st.error("Format CSV harus memiliki kolom 'Waktu' dan 'Kendaraan'.")
            except Exception as e:
                st.error(f"Gagal membaca file CSV: {e}")

    st.divider()
    st.subheader("⚙️ Kontrol Data")
    if st.button("↩️ Batalkan Terakhir", use_container_width=True):
        if st.session_state.history:
            last_entry = st.session_state.history.pop()
            kategori_terakhir = last_entry["Kendaraan"]
            if st.session_state.counts.get(kategori_terakhir, 0) > 0:
                st.session_state.counts[kategori_terakhir] -= 1
            st.session_state.last_action_msg = f"Dibatalkan: 1 {kategori_terakhir}"
            st.toast(f"Dibatalkan: 1 {kategori_terakhir}", icon="↩️")
            st.rerun()
        else:
            st.warning("Belum ada data untuk dibatalkan.")

    konfirmasi_reset = st.checkbox("Aktifkan tombol Hapus Semua")
    if st.button("🔄 Hapus Semua Data", disabled=not konfirmasi_reset, use_container_width=True):
        st.session_state.counts = {"Sepeda Motor": 0, "Mobil Penumpang": 0, "Truk / Bus": 0}
        st.session_state.history = []
        st.session_state.survey_start_time = None
        st.session_state.last_alert_slot = 0
        st.session_state.last_action_msg = "Semua data telah dihapus."
        st.rerun()

# --- AREA UTAMA ---
lokasi_teks = (
    f"Lokasi: {ruas_jalan if ruas_jalan else 'Belum diisi'} | "
    f"Arah: {arah_arus} | "
    f"Hambatan Samping: {hambatan_samping} | "
    f"Kapasitas (C): {kapasitas_c:,.1f} SMP/jam"
)
if surveyor:
    lokasi_teks += f" | Petugas Survei: {surveyor}"

st.markdown(f"""
<div class="hero-banner">
    <div class="hero-badge">⚡ Patroli Lalu Lintas PKJI 2023</div>
    <div class="hero-title">🚦 Traffic Counter</div>
    <div class="hero-sub">{lokasi_teks}</div>
</div>
""", unsafe_allow_html=True)

with st.expander("📖 Panduan Cara Mengoperasikan Aplikasi", expanded=False):
    st.markdown("""
    ### Langkah Cepat Pengoperasian di Lapangan maupun Saat Presentasi
    1. **Isi Identitas, Hambatan Samping & Parameter Survei (Panel Kiri):**
       * Masukkan **Nama Ruas Jalan**, pilih **Arah / Lajur Pergerakan**, pilih kelas **Hambatan Samping** (`SR` s.d. `ST`), dan isi **Nama Petugas Survei**.
       * Pilih **Profil EMP** sesuai acuan PKJI 2023 (atau atur nilai EMP **SM**, **MP**, dan **KS** secara manual).
       * Tentukan **Kapasitas Jalan (`C`)**—bisa ketik langsung dalam `SMP/jam` atau pakai **Kalkulator Cepat PKJI (`C0 × FCLJ × FCPA × FCHS × FCUK`)**.
       * Pilih **Interval Rekap** (bawaan `15` menit) dan tentukan **Dasar konversi arus ke `SMP/jam` (`Q`)**.
    2. **Mulai Pencacahan Kendaraan:**
       * Klik **▶️ Mulai Waktu** di panel kiri (atau pewaktu otomatis berjalan saat pencacahan pertama dimulai).
       * Gunakan tombol **`+1`** untuk tiap kendaraan yang melintas, atau tombol **`+5`** untuk pencatatan cepat saat kendaraan melintas beruntun.
       * Jika salah tekan, klik **↩️ Batalkan Terakhir** untuk membatalkan satu catatan terakhir beserta jumlah kategorinya.
    3. **Baca Indikator Volume, Arus (`Q`) & Derajat Kejenuhan (`DJ`):**
       * Kartu ringkasan menampilkan jumlah unit, persentase komposisi, kontribusi `SMP`, total unit, arus ekuivalen **$Q = \\text{Total SMP} \\times \\frac{60}{\\text{durasi (menit)}}$** (`SMP/jam`), serta **$DJ = \\frac{Q}{C}$**.
       * Warna kartu derajat kejenuhan membantu membaca kondisi lalu lintas secara cepat: **Lancar / Stabil** (`DJ < 0,75`), **Mendekati Kapasitas** (`0,75–0,85`), atau **Padat / Jenuh** (`DJ > 0,85`).
    4. **Gunakan Tab Analisis, Ringkasan & Unduh `.CSV`:**
       * **Grafik Kategori:** Bandingkan jumlah kendaraan (`unit`) dan setara `SMP` antar jenis kendaraan.
       * **Rekap Interval & Jam Puncak:** Lihat rekapitulasi per slot waktu (lengkap dengan kolom **Hambatan Samping**), interval arus tertinggi, serta rasio puncak terhadap rata-rata slot.
       * **Ringkasan Siap Salin:** Salin teks narasi hasil survei otomatis ke laporan atau *slide* presentasi.
       * **Catatan Data & Unduh CSV:** Unduh **Semua Lengkap (`.CSV`)**, **Rekap Interval (`.CSV`)**, atau **Catatan Lengkap (`.CSV`)**, atau unggah file `.CSV` lama untuk digabungkan ke sesi aktif.
    5. **Hapus Data dengan Aman:**
       * Centang **Aktifkan tombol Hapus Semua** di panel kiri terlebih dahulu sebelum menekan **🔄 Hapus Semua Data** agar data tidak terhapus tidak sengaja.
    """)

emp_map = {
    "Sepeda Motor": emp_sm,
    "Mobil Penumpang": emp_mp,
    "Truk / Bus": emp_ks
}

def catat_kendaraan(jenis, jumlah=1):
    if st.session_state.survey_start_time is None:
        st.session_state.survey_start_time = time.time()
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    st.session_state.counts["Sepeda Motor"] = int(st.session_state.counts.get("Sepeda Motor", 0))
    st.session_state.counts["Mobil Penumpang"] = int(st.session_state.counts.get("Mobil Penumpang", 0))
    st.session_state.counts["Truk / Bus"] = int(st.session_state.counts.get("Truk / Bus", 0))
    st.session_state.counts[jenis] += jumlah
    for _ in range(jumlah):
        st.session_state.history.append({
            "Waktu": now_str,
            "Ruas Jalan": ruas_jalan if ruas_jalan else "-",
            "Arah": arah_arus,
            "Hambatan Samping": hambatan_samping,
            "Petugas Survei": surveyor if surveyor else "-",
            "Kendaraan": jenis,
            "EMP": emp_map[jenis]
        })
    st.session_state.last_action_msg = f"Tercatat +{jumlah} {jenis} ({now_str})"

st.markdown('<div class="section-tag">1. Panel Penghitung Kendaraan (+1 & Tambah Cepat +5)</div>', unsafe_allow_html=True)
st.caption(f"Status terakhir: **{st.session_state.last_action_msg}**")

col_btn1, col_btn2, col_btn3 = st.columns(3)

with col_btn1:
    if st.button("🏍️ +1 SEPEDA MOTOR (SM)", use_container_width=True, type="primary"):
        catat_kendaraan("Sepeda Motor", 1)
        st.rerun()
    if st.button("➕ +5 Sepeda Motor (SM)", use_container_width=True):
        catat_kendaraan("Sepeda Motor", 5)
        st.rerun()

with col_btn2:
    if st.button("🚗 +1 MOBIL PENUMPANG (MP)", use_container_width=True, type="primary"):
        catat_kendaraan("Mobil Penumpang", 1)
        st.rerun()
    if st.button("➕ +5 Mobil Penumpang (MP)", use_container_width=True):
        catat_kendaraan("Mobil Penumpang", 5)
        st.rerun()

with col_btn3:
    if st.button("🚛 +1 TRUK / BUS (KS)", use_container_width=True, type="primary"):
        catat_kendaraan("Truk / Bus", 1)
        st.rerun()
    if st.button("➕ +5 Truk / Bus (KS)", use_container_width=True):
        catat_kendaraan("Truk / Bus", 5)
        st.rerun()

st.markdown('<div class="section-tag">2. Ringkasan Volume, Arus (Q) & Derajat Kejenuhan (DJ)</div>', unsafe_allow_html=True)

motor_cnt = st.session_state.counts["Sepeda Motor"]
mobil_cnt = st.session_state.counts["Mobil Penumpang"]
truk_cnt = st.session_state.counts["Truk / Bus"]
total_cnt = motor_cnt + mobil_cnt + truk_cnt
total_smp = (motor_cnt * emp_sm) + (mobil_cnt * emp_mp) + (truk_cnt * emp_ks)

basis_menit = float(durasi_survei_menit) if durasi_survei_menit is not None else float(st.session_state.interval_minutes)
q_smp_per_jam = total_smp * (60.0 / basis_menit) if basis_menit > 0 else 0.0
dj_value = (q_smp_per_jam / kapasitas_c) if kapasitas_c > 0 else 0.0
dj_class, dj_status = klasifikasi_dj(dj_value)

def persen(val, tot):
    return f"{(val / tot * 100):.1f}%" if tot > 0 else "0.0%"

c1, c2, c3, c4, c5, c6 = st.columns(6)

with c1:
    st.markdown(f"""
    <div class="metric-card motor">
        <div class="metric-title">🏍️ Sepeda Motor (SM)</div>
        <div class="metric-value">{motor_cnt}</div>
        <div class="metric-sub">{persen(motor_cnt, total_cnt)} | {(motor_cnt * emp_sm):.2f} SMP</div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown(f"""
    <div class="metric-card mobil">
        <div class="metric-title">🚗 Mobil Penumpang (MP)</div>
        <div class="metric-value">{mobil_cnt}</div>
        <div class="metric-sub">{persen(mobil_cnt, total_cnt)} | {(mobil_cnt * emp_mp):.2f} SMP</div>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown(f"""
    <div class="metric-card truk">
        <div class="metric-title">🚛 Truk / Bus (KS)</div>
        <div class="metric-value">{truk_cnt}</div>
        <div class="metric-sub">{persen(truk_cnt, total_cnt)} | {(truk_cnt * emp_ks):.2f} SMP</div>
    </div>
    """, unsafe_allow_html=True)

with c4:
    st.markdown(f"""
    <div class="metric-card total">
        <div class="metric-title">📊 Total Kendaraan</div>
        <div class="metric-value">{total_cnt}</div>
        <div class="metric-sub">Unit Tercatat</div>
    </div>
    """, unsafe_allow_html=True)

with c5:
    st.markdown(f"""
    <div class="metric-card smp">
        <div class="metric-title">🛣️ Arus Lalu Lintas (Q)</div>
        <div class="metric-value">{q_smp_per_jam:,.1f}</div>
        <div class="metric-sub">SMP/jam ({total_smp:.2f} SMP/{basis_menit:.0f}m)</div>
    </div>
    """, unsafe_allow_html=True)

with c6:
    st.markdown(f"""
    <div class="metric-card {dj_class}">
        <div class="metric-title">📉 Derajat Kejenuhan (DJ)</div>
        <div class="metric-value">{dj_value:.3f}</div>
        <div class="metric-sub">{dj_status}</div>
    </div>
    """, unsafe_allow_html=True)

# --- ANALISIS GRAFIK, REKAP INTERVAL, RINGKASAN LAPORAN & UNDUH CSV ---
if st.session_state.history:
    st.markdown('<div class="section-tag">3. Analisis Interval, Ringkasan Laporan & Unduh Data</div>', unsafe_allow_html=True)
    tab1, tab2, tab3, tab4 = st.tabs([
        "📊 Grafik Kategori",
        "📈 Rekap Interval & Jam Puncak",
        "📝 Ringkasan Siap Salin",
        "⏱️ Catatan Data & Unduh CSV"
    ])

    df = pd.DataFrame(st.session_state.history)
    if "Hambatan Samping" not in df.columns:
        df["Hambatan Samping"] = hambatan_samping
    df["dt"] = pd.to_datetime(df["Waktu"], errors="coerce")
    df_valid_dt = df.dropna(subset=["dt"]).copy()

    freq_str = f"{st.session_state.interval_minutes}min"
    if not df_valid_dt.empty:
        df_valid_dt["slot"] = df_valid_dt["dt"].dt.floor(freq_str)
        rekap_rows = []
        for slot_time, grp in df_valid_dt.groupby("slot"):
            sm_s = int((grp["Kendaraan"] == "Sepeda Motor").sum())
            mp_s = int((grp["Kendaraan"] == "Mobil Penumpang").sum())
            ks_s = int((grp["Kendaraan"] == "Truk / Bus").sum())
            tot_u = sm_s + mp_s + ks_s
            tot_s = float(grp["EMP"].sum()) if "EMP" in grp.columns else (sm_s * emp_sm + mp_s * emp_mp + ks_s * emp_ks)
            q_slot = tot_s * (60.0 / float(st.session_state.interval_minutes)) if st.session_state.interval_minutes > 0 else 0.0
            dj_slot = (q_slot / kapasitas_c) if kapasitas_c > 0 else 0.0
            _, status_slot = klasifikasi_dj(dj_slot)
            hs_slot = grp["Hambatan Samping"].mode().iloc[0] if not grp["Hambatan Samping"].mode().empty else hambatan_samping
            rekap_rows.append({
                "Interval Mulai": slot_time.strftime("%Y-%m-%d %H:%M"),
                "Interval Menit": int(st.session_state.interval_minutes),
                "Ruas Jalan": ruas_jalan if ruas_jalan else "-",
                "Arah": arah_arus,
                "Hambatan Samping": hs_slot,
                "Petugas Survei": surveyor if surveyor else "-",
                "SM (unit)": sm_s,
                "MP (unit)": mp_s,
                "KS (unit)": ks_s,
                "Total Kendaraan": tot_u,
                "Total SMP": round(tot_s, 2),
                "Arus Slot Q (SMP/jam)": round(q_slot, 1),
                "Kapasitas C (SMP/jam)": round(kapasitas_c, 1),
                "Derajat Kejenuhan Slot (DJ)": round(dj_slot, 3),
                "Status Slot": status_slot
            })
        df_rekap = pd.DataFrame(rekap_rows)
    else:
        df_rekap = pd.DataFrame()

    if not df_rekap.empty:
        max_smp_row = df_rekap.loc[df_rekap["Total SMP"].idxmax()]
        avg_smp_slot = df_rekap["Total SMP"].mean()
        rasio_puncak = (max_smp_row["Total SMP"] / avg_smp_slot) if avg_smp_slot > 0 else 0.0
        peak_slot_str = str(max_smp_row["Interval Mulai"])
        peak_smp_val = f"{max_smp_row['Total SMP']:.2f} SMP"
    else:
        rasio_puncak = 0.0
        peak_slot_str = "-"
        peak_smp_val = "0.00 SMP"

    df_log_lengkap = df.drop(columns=["dt"]).copy()
    df_log_lengkap["Kontribusi SMP"] = df_log_lengkap["EMP"].astype(float)
    df_log_lengkap["EMP SM"] = emp_sm
    df_log_lengkap["EMP MP"] = emp_mp
    df_log_lengkap["EMP KS"] = emp_ks
    df_log_lengkap["Profil EMP"] = preset_pilihan
    df_log_lengkap["Dasar Durasi (menit)"] = basis_menit
    df_log_lengkap["Total Kendaraan Sesi"] = total_cnt
    df_log_lengkap["Total SMP Sesi"] = round(total_smp, 2)
    df_log_lengkap["Arus Q (SMP/jam)"] = round(q_smp_per_jam, 1)
    df_log_lengkap["Kapasitas C (SMP/jam)"] = round(kapasitas_c, 1)
    df_log_lengkap["Derajat Kejenuhan (DJ)"] = round(dj_value, 3)
    df_log_lengkap["Status Kondisi Arus"] = dj_status

    ringkasan_rows = [
        {"Bagian": "RINGKASAN", "Keterangan": "Waktu Ekspor", "Nilai": datetime.now().strftime("%Y-%m-%d %H:%M:%S")},
        {"Bagian": "RINGKASAN", "Keterangan": "Ruas Jalan", "Nilai": ruas_jalan if ruas_jalan else "-"},
        {"Bagian": "RINGKASAN", "Keterangan": "Arah Pergerakan", "Nilai": arah_arus},
        {"Bagian": "RINGKASAN", "Keterangan": "Hambatan Samping", "Nilai": hambatan_samping},
        {"Bagian": "RINGKASAN", "Keterangan": "Petugas Survei", "Nilai": surveyor if surveyor else "-"},
        {"Bagian": "RINGKASAN", "Keterangan": "Durasi Pewaktu Aktif", "Nilai": durasi_timer_str},
        {"Bagian": "RINGKASAN", "Keterangan": "Interval Rekap (menit)", "Nilai": st.session_state.interval_minutes},
        {"Bagian": "RINGKASAN", "Keterangan": "Dasar Durasi Konversi Q (menit)", "Nilai": basis_menit},
        {"Bagian": "RINGKASAN", "Keterangan": "Profil EMP", "Nilai": preset_pilihan},
        {"Bagian": "RINGKASAN", "Keterangan": "EMP Sepeda Motor (SM)", "Nilai": emp_sm},
        {"Bagian": "RINGKASAN", "Keterangan": "EMP Mobil Penumpang (MP)", "Nilai": emp_mp},
        {"Bagian": "RINGKASAN", "Keterangan": "EMP Kendaraan Sedang / Truk & Bus (KS)", "Nilai": emp_ks},
        {"Bagian": "RINGKASAN", "Keterangan": "Jumlah Sepeda Motor (SM)", "Nilai": motor_cnt},
        {"Bagian": "RINGKASAN", "Keterangan": "Jumlah Mobil Penumpang (MP)", "Nilai": mobil_cnt},
        {"Bagian": "RINGKASAN", "Keterangan": "Jumlah Truk / Bus (KS)", "Nilai": truk_cnt},
        {"Bagian": "RINGKASAN", "Keterangan": "Total Kendaraan (unit)", "Nilai": total_cnt},
        {"Bagian": "RINGKASAN", "Keterangan": "Total SMP Tercatat", "Nilai": round(total_smp, 2)},
        {"Bagian": "RINGKASAN", "Keterangan": "Arus Ekuivalen Q (SMP/jam)", "Nilai": round(q_smp_per_jam, 1)},
        {"Bagian": "RINGKASAN", "Keterangan": "Kapasitas Jalan C (SMP/jam)", "Nilai": round(kapasitas_c, 1)},
        {"Bagian": "RINGKASAN", "Keterangan": "Derajat Kejenuhan (DJ)", "Nilai": round(dj_value, 3)},
        {"Bagian": "RINGKASAN", "Keterangan": "Status Kondisi Arus", "Nilai": dj_status},
        {"Bagian": "RINGKASAN", "Keterangan": "Interval Arus Tertinggi", "Nilai": peak_slot_str},
        {"Bagian": "RINGKASAN", "Keterangan": "SMP Interval Puncak", "Nilai": peak_smp_val},
        {"Bagian": "RINGKASAN", "Keterangan": "Rasio Puncak / Rata-rata Slot", "Nilai": round(rasio_puncak, 2)},
    ]
    df_ringkasan_csv = pd.DataFrame(ringkasan_rows)

    bagian_ringkasan = "=== 1. RINGKASAN PARAMETER & ANALISIS LALU LINTAS ===\n" + df_ringkasan_csv.to_csv(index=False)
    bagian_rekap = ("\n=== 2. REKAP PER INTERVAL WAKTU ===\n" + df_rekap.to_csv(index=False)) if not df_rekap.empty else ""
    bagian_log = "\n=== 3. CATATAN PENCATATAN LENGKAP ===\n" + df_log_lengkap.to_csv(index=False)
    csv_semua_lengkap = (bagian_ringkasan + bagian_rekap + bagian_log).encode("utf-8")

    with tab1:
        chart_df = pd.DataFrame({
            "Kategori": ["Sepeda Motor (SM)", "Mobil Penumpang (MP)", "Truk / Bus (KS)"],
            "Jumlah (Unit)": [motor_cnt, mobil_cnt, truk_cnt],
            "Setara (SMP)": [motor_cnt * emp_sm, mobil_cnt * emp_mp, truk_cnt * emp_ks]
        }).set_index("Kategori")
        st.bar_chart(chart_df, height=320)

    with tab2:
        st.caption(f"Rekapitulasi otomatis per interval **{st.session_state.interval_minutes} menit**.")
        if not df_rekap.empty:
            m_p1, m_p2, m_p3 = st.columns(3)
            m_p1.metric("🔥 Interval Arus Tertinggi", peak_slot_str)
            m_p2.metric("🚗 SMP pada Interval Puncak", peak_smp_val)
            m_p3.metric("📐 Rasio Puncak / Rata-rata Slot", f"{rasio_puncak:.2f}")

            line_df = df_rekap.set_index("Interval Mulai")[["SM (unit)", "MP (unit)", "KS (unit)", "Total SMP"]]
            st.line_chart(line_df, height=300)
            st.dataframe(df_rekap, use_container_width=True)
        else:
            st.info("Format waktu pada data belum dapat dikelompokkan ke interval.")

    with tab3:
        peak_info = (
            f"Interval puncak tercatat pada {peak_slot_str} sebesar {peak_smp_val}."
            if not df_rekap.empty else "Belum ada rekap interval waktu."
        )
        ringkasan_teks = (
            f"Hasil survei lalu lintas di ruas {ruas_jalan if ruas_jalan else '[Nama Ruas]'} "
            f"(arah {arah_arus}, hambatan samping {hambatan_samping}) mencatat total {total_cnt} kendaraan "
            f"(SM: {motor_cnt}, MP: {mobil_cnt}, KS: {truk_cnt}) atau setara {total_smp:.2f} SMP. "
            f"Dengan dasar {basis_menit:.0f} menit, arus ekuivalen (Q) sebesar {q_smp_per_jam:,.1f} SMP/jam "
            f"terhadap kapasitas jalan (C) {kapasitas_c:,.1f} SMP/jam menghasilkan Derajat Kejenuhan (DJ) = {dj_value:.3f} "
            f"({dj_status}). {peak_info}"
        )
        st.markdown("**Teks Ringkasan Otomatis (Siap Disalin ke Laporan / Slide):**")
        st.code(ringkasan_teks, language="text")

    with tab4:
        st.dataframe(df_log_lengkap.iloc[::-1], use_container_width=True, height=250)

        nama_base = ruas_jalan.replace(" ", "_").lower() if ruas_jalan else "survei_lalin"
        col_dl1, col_dl2, col_dl3 = st.columns(3)
        with col_dl1:
            st.download_button(
                label="📦 Unduh Semua Lengkap (.CSV)",
                data=csv_semua_lengkap,
                file_name=f"{nama_base}_laporan_lengkap.csv",
                mime="text/csv",
                use_container_width=True
            )
        with col_dl2:
            csv_rekap = (df_rekap if not df_rekap.empty else df_log_lengkap).to_csv(index=False).encode("utf-8")
            st.download_button(
                label="📊 Unduh Rekap Interval (.CSV)",
                data=csv_rekap,
                file_name=f"{nama_base}_rekap_interval.csv",
                mime="text/csv",
                use_container_width=True
            )
        with col_dl3:
            csv_raw = df_log_lengkap.to_csv(index=False).encode("utf-8")
            st.download_button(
                label="📥 Unduh Catatan Lengkap (.CSV)",
                data=csv_raw,
                file_name=f"{nama_base}_catatan_lengkap.csv",
                mime="text/csv",
                use_container_width=True
            )
else:
    st.info("👆 Klik tombol kendaraan (+1 atau +5) di atas—atau unggah file `.CSV` lama di panel kiri—untuk mulai melihat analisis dan grafik.")
