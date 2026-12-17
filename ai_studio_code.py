import html
import math
import random
from datetime import datetime
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
import streamlit.components.v1 as components

# ==============================================================================
# KONFIGURASI HALAMAN & TEMA ORANYE NANOTEKNOLOGI PANGAN
# ==============================================================================
st.set_page_config(
    page_title="Card & Calc — Kimia Analitik · Nanoteknologi Pangan",
    page_icon="🧪",
    layout="wide",
    initial_sidebar_state="expanded",
)

THEME_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@600;700&family=IBM+Plex+Mono:wght@400;600&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', sans-serif;
}

.stApp {
    background-color: #FFFBF6;
    color: #1C1917;
}

h1, h2, h3 {
    font-family: 'Bricolage Grotesque', sans-serif !important;
    color: #1C1917;
}

code, pre, .mono-val {
    font-family: 'IBM Plex Mono', monospace !important;
}

/* Tombol utama bernuansa oranye Nanoteknologi Pangan */
div.stButton > button[kind="primary"] {
    background-color: #EA580C;
    border-color: #EA580C;
    color: #FFFFFF;
    border-radius: 12px;
    font-weight: 600;
    transition: transform 0.15s ease, background-color 0.15s ease;
}

div.stButton > button[kind="primary"]:hover {
    background-color: #C2410C;
    border-color: #C2410C;
    transform: translateY(-1px);
}

div.stButton > button[kind="secondary"] {
    border-radius: 12px;
    border-color: #FED7AA;
    background-color: #FFFFFF;
    color: #44403C;
}

div.stButton > button[kind="secondary"]:hover {
    border-color: #F97316;
    color: #EA580C;
    background-color: #FFF7ED;
}

/* Styling kartu metrik & panel */
div[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #FED7AA;
    border-radius: 14px;
    padding: 12px 16px;
}

div[data-testid="stMetricValue"] {
    font-family: 'IBM Plex Mono', monospace;
    color: #EA580C;
}

/* Tab bar oranye */
button[data-baseweb="tab"][aria-selected="true"] {
    color: #EA580C !important;
    border-bottom-color: #EA580C !important;
    font-weight: 700 !important;
}

/* Sidebar hangat */
section[data-testid="stSidebar"] {
    background-color: #FFF7ED;
    border-right: 1px solid #FED7AA;
}
</style>
"""
st.markdown(THEME_CSS, unsafe_allow_html=True)

# ==============================================================================
# DATASET KIMIA ANALITIK & NANOTEKNOLOGI PANGAN
# ==============================================================================
TOPIC_LABELS = {
    "nanopangan": "Nanoteknologi Pangan",
    "konsentrasi": "Larutan & Konsentrasi",
    "asam-basa": "Asam-Basa & Buffer",
    "titrasi": "Titrasi Volumetri",
    "gravimetri": "Gravimetri & Ksp",
    "spektrofotometri": "Spektrofotometri UV-Vis",
    "statistika": "Statistika Analitik",
}

DEFAULT_FLASHCARDS = [
    {
        "id": "fc-25",
        "topic": "nanopangan",
        "topicLabel": "Nanoteknologi Pangan",
        "difficulty": "Dasar",
        "question": "Bagaimana metode Spektrofotometri UV-Vis digunakan untuk menghitung Efisiensi Enkapsulasi (%EE) nanopartikel kurkumin atau β-karoten pangan?",
        "hint": "Bandingkan jumlah senyawa bioaktif bebas yang tidak terenkapsulasi dengan total bioaktif awal.",
        "answer": "Setelah nanopartikel disentrifugasi atau disaring membran, supernatan yang berisi senyawa bioaktif bebas diukur absorbansinya pada λ_maks (~425 nm untuk kurkumin, ~450 nm untuk β-karoten). Selisih dari total awal menyatakan efisiensi enkapsulasi.",
        "formula": "%EE = [(C_total − C_bebas) / C_total] × 100%",
        "example": "Kurkumin awal 50 ppm, supernatan bebas terbaca 4,5 ppm → %EE = [(50 − 4,5) / 50] × 100% = 91,0%.",
        "labTip": "Gunakan pelarut pengekstrak (etanol/metanol) sebagai blanko agar serapan polimer penyalut tidak mengganggu.",
    },
    {
        "id": "fc-26",
        "topic": "nanopangan",
        "topicLabel": "Nanoteknologi Pangan",
        "difficulty": "Menengah",
        "question": "Mengapa pengukuran pH dan Potensial Zeta sangat krusial dalam menjaga kestabilan nanoemulsi atau nanoliposom pangan?",
        "hint": "Perhatikan muatan permukaan droplet saat pH mendekati titik isoelektrik emulsifier protein.",
        "answer": "Muatan permukaan nanopartikel dipengaruhi pH media. Jika pH mendekati titik isoelektrik (pI), potensial zeta mendekati 0 mV sehingga gaya tolak elektrostatik melemah dan terjadi agregasi. Nilai |ζ| > 30 mV menandakan dispersi koloid stabil.",
        "formula": "Stabilitas Elektrostatik Baik: |Potensial Zeta (ζ)| ≥ 30 mV",
        "example": "Nanoemulsi protein whey (pI ≈ 4,8) jernih pada pH 7,0 (ζ = −36 mV), namun menggumpal pada pH 4,8.",
        "labTip": "Gunakan buffer sitrat atau fosfat pangan agar pH produk tetap jauh dari titik isoelektrik pengemulsi.",
    },
    {
        "id": "fc-27",
        "topic": "nanopangan",
        "topicLabel": "Nanoteknologi Pangan",
        "difficulty": "Dasar",
        "question": "Bagaimana prinsip titrasi asam-basa untuk menentukan Total Asam Tertitrasi (TAT) pada sari jeruk atau produk fermentasi?",
        "hint": "Asam organik dominan dalam jeruk adalah asam sitrat, dititrasi menggunakan basa kuat NaOH.",
        "answer": "Total Asam Tertitrasi dihitung dari volume NaOH standar yang dibutuhkan hingga titik akhir fenolftalein (pH ~8,2), lalu dikonversi dengan massa ekivalen asam sitrat (Mr 192,12; n = 3).",
        "formula": "%TAT = [(V_NaOH × N_NaOH × BE_asam) / (m_sampel × 1000)] × 100%",
        "example": "10 mL sari jeruk memakai 14,2 mL NaOH 0,10 N (BE = 64,04) → %TAT = 0,91%.",
        "labTip": "Jika sari buah terlalu pekat oranye, encerkan dengan akuades bebas CO₂ atau gunakan pH-meter hingga pH 8,20.",
    },
    {
        "id": "fc-28",
        "topic": "nanopangan",
        "topicLabel": "Nanoteknologi Pangan",
        "difficulty": "Menengah",
        "question": "Apa hubungan pergeseran panjang gelombang serapan (λ_maks) pada sensor nanopartikel kemasan pintar atau pigmen antosianin terhadap ukuran dan pH?",
        "hint": "Nanopartikel logam mengalami resonansi plasmon permukaan (SPR), sedangkan antosianin berubah struktur terhadap pH.",
        "answer": "Pada nanopartikel emas/perak, agregasi menggeser pita SPR ke panjang gelombang lebih panjang (redshift). Pada antosianin, kenaikan pH mengubah kation flavilium (merah) menjadi basa kuinonoidal (biru-ungu).",
        "formula": "Pergeseran Merah (Redshift): Δλ_maks > 0 saat ukuran agregat meningkat",
        "example": "Film indikator nano-antosianin berubah dari merah muda (pH 3) menjadi ungu-biru (pH 8) mendeteksi amina pembusukan.",
        "labTip": "Rasio absorbansi A₅₂₀/A₆₂₀ sering dipakai untuk menguantifikasi indeks warna kemasan cerdas pangan.",
    },
    {
        "id": "fc-01",
        "topic": "konsentrasi",
        "topicLabel": "Larutan & Konsentrasi",
        "difficulty": "Dasar",
        "question": "Apa perbedaan mendasar antara Molaritas (M) dan Normalitas (N) dalam analisis volumetri?",
        "hint": "Perhatikan jumlah ion H⁺, OH⁻, atau elektron yang terlibat dalam reaksi.",
        "answer": "Molaritas menyatakan mol zat terlarut per liter larutan (mol/L), sedangkan Normalitas menyatakan mol ekivalen per liter larutan (ek/L).",
        "formula": "N = M × n   (n = ekivalen per mol reaksi)",
        "example": "H₂SO₄ 0,5 M pada netralisasi sempurna melepas 2 H⁺ (n = 2) sehingga Normalitasnya 1,0 N.",
        "labTip": "Untuk pereaksi redoks KMnO₄, nilai n bergantung pada pH media (n = 5 di asam kuat).",
    },
    {
        "id": "fc-02",
        "topic": "konsentrasi",
        "topicLabel": "Larutan & Konsentrasi",
        "difficulty": "Dasar",
        "question": "Mengapa hukum pengenceran M₁·V₁ = M₂·V₂ berlaku saat menambahkan pelarut murni ke larutan stok?",
        "hint": "Bandingkan jumlah mol zat terlarut sebelum dan sesudah pengenceran.",
        "answer": "Penambahan pelarut hanya memperbesar volume total (V₂ > V₁) dan menurunkan konsentrasi (M₂ < M₁), sedangkan jumlah mol zat terlarut tetap kekal (n₁ = n₂).",
        "formula": "M₁ × V₁ = M₂ × V₂   |   V_pelarut = V₂ − V₁",
        "example": "Membuat 250 mL HCl 0,1 M dari stok 2,0 M: V₁ = (0,1 × 250)/2,0 = 12,5 mL stok + akuades hingga 250 mL.",
        "labTip": "Saat mengencerkan asam pekat, selalu tuangkan asam perlahan ke dalam air di lemari asam.",
    },
    {
        "id": "fc-06",
        "topic": "asam-basa",
        "topicLabel": "Asam-Basa & Buffer",
        "difficulty": "Dasar",
        "question": "Bagaimana persamaan Henderson-Hasselbalch menjelaskan cara kerja larutan penyangga (buffer) asam?",
        "hint": "Lihat peran rasio konsentrasi basa konjugasi terhadap asam lemah.",
        "answer": "Persamaan Henderson-Hasselbalch menunjukkan pH buffer bergantung pada pKa asam lemah dan logaritma rasio [A⁻]/[HA]. Penambahan sedikit asam/basa hanya menggeser rasio ini secara kecil.",
        "formula": "pH = pKa + log₁₀([A⁻] / [HA])",
        "example": "Campuran 0,20 M CH₃COOH (pKa = 4,76) dan 0,20 M CH₃COONa menghasilkan pH = 4,76.",
        "labTip": "Kapasitas buffer maksimum tercapai pada pH = pKa dan efektif pada rentang pKa ± 1.",
    },
    {
        "id": "fc-10",
        "topic": "titrasi",
        "topicLabel": "Titrasi Volumetri",
        "difficulty": "Menengah",
        "question": "Mengapa Fenolftalein (pH 8,2–10,0) lebih tepat daripada Metil Jingga (pH 3,1–4,4) untuk titrasi CH₃COOH dengan NaOH?",
        "hint": "Periksa di mana letak titik ekivalen kurva titrasi asam lemah + basa kuat.",
        "answer": "Titik ekivalen titrasi asam asetat oleh NaOH berada di sekitar pH 8,7 (suasana basa akibat hidrolisis asetat). Fenolftalein berubah tepat di bagian curam kurva sekitar pH 8,2–10,0.",
        "formula": "Rentang Indikator Ideal: pH_ekivalen berada di dalam [pK_In ± 1]",
        "example": "Metil Jingga pada titrasi asam asetat berubah terlalu dini di zona buffer (~pH 4) sehingga galat ~50%.",
        "labTip": "Cukup gunakan 2–3 tetes indikator agar indikator tidak ikut mengonsumsi titran.",
    },
    {
        "id": "fc-11",
        "topic": "titrasi",
        "topicLabel": "Titrasi Volumetri",
        "difficulty": "Menengah",
        "question": "Apa arti penting titik setengah ekivalen (V = ½ V_ek) pada kurva titrasi asam lemah oleh basa kuat?",
        "hint": "Pada kondisi ini, tepat setengah asam lemah telah berubah menjadi basa konjugasinya.",
        "answer": "Saat V = ½ V_ek, konsentrasi [HA] = [A⁻]. Menurut persamaan Henderson-Hasselbalch, pH larutan pada titik tersebut tepat sama dengan pKa asam lemah.",
        "formula": "Pada V = 0,5 × V_ek:  [A⁻] = [HA]  ⇒  pH = pKa",
        "example": "Jika V_ek = 24,0 mL NaOH, maka pH saat penambahan 12,0 mL NaOH menunjukkan nilai pKa asam.",
        "labTip": "Metode setengah ekivalen dipakai untuk menentukan pKa asam organik yang belum diketahui.",
    },
    {
        "id": "fc-13",
        "topic": "gravimetri",
        "topicLabel": "Gravimetri & Ksp",
        "difficulty": "Dasar",
        "question": "Apa definisi Faktor Gravimetri (FG) dan bagaimana cara menghitung kadar analit?",
        "hint": "FG menghubungkan Mr analit dengan Mr bentuk endapan yang ditimbang.",
        "answer": "Faktor Gravimetri adalah rasio massa molar analit terhadap massa molar endapan dikalikan faktor stoikiometri (a/b).",
        "formula": "FG = (a × Mr_analit) / (b × Mr_endapan)   |   %Kadar = (m_endapan × FG / m_sampel) × 100%",
        "example": "Kadar Fe (Ar 55,85) sebagai Fe₂O₃ (Mr 159,69): FG = (2 × 55,85) / 159,69 = 0,6994.",
        "labTip": "Pilih bentuk endapan dengan FG kecil agar galat penimbangan relatif semakin kecil.",
    },
    {
        "id": "fc-17",
        "topic": "spektrofotometri",
        "topicLabel": "Spektrofotometri UV-Vis",
        "difficulty": "Dasar",
        "question": "Tuliskan Hukum Lambert-Beer dan rentang absorbansi optimal pada pengukuran spektrofotometri!",
        "hint": "Hubungkan A dengan absorptivitas molar ε, tebal kuvet b, dan konsentrasi c.",
        "answer": "Hukum Lambert-Beer menyatakan absorbansi berbanding lurus dengan ε, b, dan c. Pengukuran kuantitatif optimal berada di rentang 0,20 ≤ A ≤ 0,80 agar deviasi linearitas dan derau fotometrik minimal.",
        "formula": "A = ε × b × c   |   A = −log₁₀(T) = log₁₀(100 / %T)",
        "example": "Jika ε = 12.000 L·mol⁻¹·cm⁻¹, b = 1,0 cm, c = 4,0×10⁻⁵ M → A = 0,480 (%T = 33,1%).",
        "labTip": "Jika A > 0,80, lakukan pengenceran terukur terlebih dahulu.",
    },
    {
        "id": "fc-22",
        "topic": "statistika",
        "topicLabel": "Statistika Analitik",
        "difficulty": "Menengah",
        "question": "Bagaimana prinsip Uji-Q Dixon untuk memutuskan apakah data pencilan (outlier) boleh dibuang?",
        "hint": "Bandingkan selisih data mencurigakan ke tetangga terdekatnya dibagi rentang total.",
        "answer": "Uji-Q menghitung rasio jarak data curiga ke tetangga terdekatnya terhadap rentang (maks − min). Jika Q_hitung > Q_kritis pada kepercayaan 95%, data boleh ditolak secara statistik.",
        "formula": "Q_hitung = |x_curiga − x_terdekat| / (x_maks − x_min)",
        "example": "Data 10,12; 10,15; 10,16; 10,45 → Q = 0,29 / 0,33 = 0,879 > Q_kritis(4) 0,829 (ditolak).",
        "labTip": "Jangan membuang data lab hanya berdasarkan perkiraan visual tanpa uji statistik.",
    },
]

QUIZ_QUESTIONS = [
    {
        "id": "qz-13",
        "topic": "nanopangan",
        "topicLabel": "Nanoteknologi Pangan",
        "question": "Dalam pembuatan nanokapsul kurkumin dengan konsentrasi awal 40,0 mg/L, supernatan kurkumin bebas setelah sentrifugasi terbaca 3,2 mg/L di spektrofotometer UV-Vis. Berapakah Efisiensi Enkapsulasi (%EE)?",
        "options": ["88,0%", "90,0%", "92,0%", "96,8%"],
        "correctIndex": 2,
        "formula": "%EE = [(C_total − C_bebas) / C_total] × 100%",
        "explanation": "Kurkumin terenkapsulasi = 40,0 − 3,2 = 36,8 mg/L. Jadi %EE = (36,8 / 40,0) × 100% = 92,0%.",
    },
    {
        "id": "qz-14",
        "topic": "nanopangan",
        "topicLabel": "Nanoteknologi Pangan",
        "question": "Nanoemulsi β-karoten yang disalut protein kasein (pI = 4,6) memiliki potensial zeta −38 mV pada pH 7,0. Apa yang terjadi jika larutan diturunkan pH-nya menjadi 4,6?",
        "options": [
            "Potensial zeta melonjak ke +60 mV dan semakin stabil",
            "Muatan permukaan mendekati 0 mV sehingga droplet mudah mengalami agregasi",
            "Panjang gelombang serapan berubah ke sinar gamma",
            "Konsentrasi molar larutan naik dua kali lipat",
        ],
        "correctIndex": 1,
        "formula": "Pada pH ≈ pI: muatan bersih ≈ 0 ⇒ tolakan elektrostatik minimal",
        "explanation": "Saat pH menyamai titik isoelektrik protein penyalut (4,6), potensial zeta mendekati nol sehingga partikel mudah menggumpal.",
    },
    {
        "id": "qz-01",
        "topic": "konsentrasi",
        "topicLabel": "Larutan & Konsentrasi",
        "question": "Sebanyak 2,65 g Na₂CO₃ (Mr = 105,99 g/mol) dilarutkan dalam akuades hingga tepat 250,0 mL. Berapakah Molaritasnya?",
        "options": ["0,050 M", "0,100 M", "0,200 M", "0,250 M"],
        "correctIndex": 1,
        "formula": "M = (massa / Mr) / V(L)",
        "explanation": "Mol = 2,65 / 105,99 = 0,0250 mol. Volume = 0,250 L. Jadi M = 0,0250 / 0,250 = 0,100 M.",
    },
    {
        "id": "qz-03",
        "topic": "asam-basa",
        "topicLabel": "Asam-Basa & Buffer",
        "question": "Larutan penyangga dibuat dengan mencampurkan 0,15 M CH₃COOH (pKa = 4,76) dan 0,15 M CH₃COONa dalam volume sama. Berapakah pH buffer tersebut?",
        "options": ["3,76", "4,76", "5,76", "7,00"],
        "correctIndex": 1,
        "formula": "pH = pKa + log₁₀([A⁻] / [HA])",
        "explanation": "Karena [A⁻] = [HA], maka log₁₀(1) = 0 sehingga pH = pKa = 4,76.",
    },
    {
        "id": "qz-06",
        "topic": "titrasi",
        "topicLabel": "Titrasi Volumetri",
        "question": "Pada titrasi 25,0 mL asam format HCOOH 0,10 M (pKa = 3,75) oleh NaOH 0,10 M, berapakah pH saat volume NaOH yang ditambahkan 12,5 mL?",
        "options": ["2,38", "3,75", "7,00", "8,25"],
        "correctIndex": 1,
        "formula": "Pada V = ½ V_ek: pH = pKa",
        "explanation": "12,5 mL adalah titik setengah ekivalen (V_ek = 25,0 mL), sehingga pH = pKa = 3,75.",
    },
    {
        "id": "qz-10",
        "topic": "spektrofotometri",
        "topicLabel": "Spektrofotometri UV-Vis",
        "question": "Suatu larutan pigmen pangan diukur pada kuvet 1,00 cm menghasilkan %T = 25,0%. Berapakah absorbansinya (A)?",
        "options": ["0,250", "0,398", "0,602", "0,750"],
        "correctIndex": 2,
        "formula": "A = −log₁₀(T) = 2 − log₁₀(%T)",
        "explanation": "T = 0,250 → A = −log₁₀(0,250) = log₁₀(4) = 0,602.",
    },
    {
        "id": "qz-12",
        "topic": "statistika",
        "topicLabel": "Statistika Analitik",
        "question": "Empat kali pengukuran volume titrasi menghasilkan data (mL): 20,10; 20,14; 20,12; dan 20,50. Berapakah nilai Q_hitung untuk data 20,50?",
        "options": ["0,68", "0,85", "0,90", "0,95"],
        "correctIndex": 2,
        "formula": "Q_hitung = |x_curiga − x_terdekat| / (x_maks − x_min)",
        "explanation": "Jarak ke tetangga = |20,50 − 20,14| = 0,36. Rentang = 20,50 − 20,10 = 0,40. Q = 0,36 / 0,40 = 0,90.",
    },
]

REAGENT_DATA = [
    {"Senyawa": "Kalium Hidrogen Ftalat (KHP)", "Rumus": "KHC₈H₄O₄", "Mr (g/mol)": 204.22, "Valensi": 1, "Peran": "Standar Primer NaOH"},
    {"Senyawa": "Natrium Karbonat Anhidrat", "Rumus": "Na₂CO₃", "Mr (g/mol)": 105.99, "Valensi": 2, "Peran": "Standar Primer HCl/H₂SO₄"},
    {"Senyawa": "Asam Sitrat Anhidrat", "Rumus": "C₆H₈O₇", "Mr (g/mol)": 192.12, "Valensi": 3, "Peran": "Analit Asam Pangan"},
    {"Senyawa": "Natrium Hidroksida", "Rumus": "NaOH", "Mr (g/mol)": 40.00, "Valensi": 1, "Peran": "Titran Alkalimetri"},
    {"Senyawa": "Asam Klorida", "Rumus": "HCl", "Mr (g/mol)": 36.46, "Valensi": 1, "Peran": "Titran Asidimetri"},
    {"Senyawa": "Kalium Permanganat", "Rumus": "KMnO₄", "Mr (g/mol)": 158.03, "Valensi": 5, "Peran": "Titran Redoks"},
    {"Senyawa": "Dinatrium EDTA Dihidrat", "Rumus": "Na₂H₂Y·2H₂O", "Mr (g/mol)": 372.24, "Valensi": 1, "Peran": "Titran Kompleksometri"},
]

INDICATOR_DATA = [
    {"Indikator": "Metil Jingga", "Trayek pH": "3.1 – 4.4", "Warna Asam": "Merah", "Warna Basa": "Kuning-Jingga", "low": 3.1, "high": 4.4, "acid_hex": "#DC2626", "base_hex": "#F59E0B"},
    {"Indikator": "Metil Merah", "Trayek pH": "4.4 – 6.2", "Warna Asam": "Merah", "Warna Basa": "Kuning", "low": 4.4, "high": 6.2, "acid_hex": "#DC2626", "base_hex": "#EAB308"},
    {"Indikator": "Bromtimol Biru", "Trayek pH": "6.0 – 7.6", "Warna Asam": "Kuning", "Warna Basa": "Biru", "low": 6.0, "high": 7.6, "acid_hex": "#EAB308", "base_hex": "#0284C7"},
    {"Indikator": "Fenolftalein (PP)", "Trayek pH": "8.2 – 10.0", "Warna Asam": "Tak Berwarna", "Warna Basa": "Magenta", "low": 8.2, "high": 10.0, "acid_hex": "#E7E5E4", "base_hex": "#DB2777"},
]

DIXON_Q_95 = {3: 0.970, 4: 0.829, 5: 0.710, 6: 0.625, 7: 0.568, 8: 0.526, 9: 0.493, 10: 0.466}

# ==============================================================================
# INISIALISASI SESSION STATE
# ==============================================================================
if "custom_cards" not in st.session_state:
    st.session_state.custom_cards = []
if "mastery" not in st.session_state:
    st.session_state.mastery = {}
if "card_idx" not in st.session_state:
    st.session_state.card_idx = 0
if "calc_history" not in st.session_state:
    st.session_state.calc_history = []
if "quiz_idx" not in st.session_state:
    st.session_state.quiz_idx = 0
if "quiz_score" not in st.session_state:
    st.session_state.quiz_score = 0
if "quiz_answered" not in st.session_state:
    st.session_state.quiz_answered = None

# ==============================================================================
# FUNGSI PERHITUNGAN KIMIA ANALITIK
# ==============================================================================
def calc_titration_ph(mode: str, ca: float, va: float, cb: float, vb: float, pka: float) -> float:
    kw = 1e-14
    vt = va + vb
    if vt <= 0:
        return 7.0
    c_a = (ca * va) / vt
    c_t = (cb * vb) / vt
    k_w = 10 ** (-pka)

    def balance(ph: float) -> float:
        h = 10 ** (-ph)
        oh = kw / h
        if mode == "Asam Kuat + Basa Kuat":
            return c_t + h - c_a - oh
        elif mode == "Asam Lemah + Basa Kuat":
            a_minus = (c_a * k_w) / (k_w + h)
            return c_t + h - a_minus - oh
        else:
            bh_plus = (c_a * k_w) / (k_w + oh)
            return bh_plus + h - c_t - oh

    low, high = 0.0, 14.0
    for _ in range(55):
        mid = (low + high) / 2.0
        if balance(mid) > 0:
            low = mid
        else:
            high = mid
    return (low + high) / 2.0


def render_nanolabu_mascot():
    """Render maskot Si NanoLabu yang interaktif & bergerak mulus menggunakan HTML/SVG."""
    html_code = """
    <div style="display:flex;align-items:center;gap:14px;background:#FFFFFF;border:1px solid #FED7AA;border-radius:16px;padding:10px 14px;font-family:'Plus Jakarta Sans',sans-serif;box-sizing:border-box;">
      <style>
        @keyframes labDance { 0%,100%{transform:translateY(0) rotate(-3deg)} 50%{transform:translateY(-5px) rotate(3deg)} }
        @keyframes blink { 0%,92%,100%{transform:scaleY(1)} 96%{transform:scaleY(0.1)} }
        @keyframes wave { 0%,100%{transform:translateX(-4px)} 50%{transform:translateX(4px)} }
        @keyframes bubble { 0%{transform:translateY(10px) scale(0.6);opacity:0} 40%{opacity:0.9} 100%{transform:translateY(-20px) scale(1.1);opacity:0} }
        .flask { cursor:pointer; animation: labDance 3s ease-in-out infinite; }
        .eyes { transform-box:fill-box; transform-origin:center; animation: blink 3.6s ease-in-out infinite; }
        .liq { animation: wave 2.2s ease-in-out infinite; }
        .b1 { animation: bubble 2s ease-in infinite; }
        .b2 { animation: bubble 2.6s ease-in 0.8s infinite; }
      </style>
      <div class="flask" onclick="nextTip()" title="Klik Si NanoLabu!">
        <svg width="58" height="58" viewBox="0 0 88 88">
          <defs><clipPath id="fc"><path d="M35 16 L53 16 L53 31 L69 60 C71 65 67 71 61 71 L27 71 C21 71 17 65 19 60 L35 31 Z"/></clipPath></defs>
          <circle cx="38" cy="26" r="2.3" fill="#FB923C" class="b1"/>
          <circle cx="48" cy="23" r="1.9" fill="#FBBF24" class="b2"/>
          <g clip-path="url(#fc)">
            <g class="liq">
              <rect x="8" y="42" width="72" height="36" fill="#F97316"/>
              <path d="M8 42 Q 26 36, 44 42 T 80 42 L80 49 L8 49 Z" fill="#FB923C"/>
            </g>
          </g>
          <path d="M35 16 L53 16 L53 31 L69 60 C71 65 67 71 61 71 L27 71 C21 71 17 65 19 60 L35 31 Z" fill="none" stroke="#EA580C" stroke-width="2.8"/>
          <rect x="32" y="12" width="24" height="5" rx="2.5" fill="#EA580C"/>
          <g class="eyes">
            <circle cx="37" cy="52" r="2.4" fill="#1C1917"/>
            <circle cx="51" cy="52" r="2.4" fill="#1C1917"/>
          </g>
          <path d="M40.5 55.5 Q 44 59.5, 47.5 55.5" fill="none" stroke="#1C1917" stroke-width="2" stroke-linecap="round"/>
        </svg>
      </div>
      <div style="flex:1;min-width:0;">
        <div style="font-size:12px;font-weight:700;color:#EA580C;margin-bottom:2px;">Si NanoLabu · Klik labu untuk ganti tips!</div>
        <div id="tipText" style="font-size:12px;color:#44403C;line-height:1.4;">Nanoemulsi &lt; 100 nm tampak jernih karena lebih kecil dari panjang gelombang cahaya tampak!</div>
      </div>
      <script>
        const tips = [
          "Nanoemulsi < 100 nm tampak jernih karena lebih kecil dari panjang gelombang cahaya tampak!",
          "Saat V_titran = 1/2 V_ekivalen, pH larutan asam lemah tepat sama dengan pKa!",
          "Gunakan kuvet kuarsa untuk daerah UV (< 340 nm) agar wadah tidak menyerap sinar.",
          "Potensial zeta di atas |30 mV| menjaga nanopartikel pangan tidak menggumpal.",
          "Uji-Q Dixon memastikan data pencilan diuji secara statistik sebelum ditolak."
        ];
        let i = 0;
        function nextTip() {
          i = (i + 1) % tips.length;
          document.getElementById("tipText").innerText = tips[i];
        }
      </script>
    </div>
    """
    components.html(html_code, height=96)


def render_flip_card(card: dict):
    """Render kartu Flashcard 3D flip mulus di dalam Streamlit."""
    q = html.escape(card["question"])
    h = html.escape(card["hint"])
    a = html.escape(card["answer"])
    f = html.escape(card["formula"])
    ex = html.escape(card["example"])
    tip = html.escape(card["labTip"])
    topic = html.escape(card["topicLabel"])
    diff = html.escape(card["difficulty"])

    html_code = f"""
    <style>
      @import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@600;700&family=IBM+Plex+Mono:wght@400;600&family=Plus+Jakarta+Sans:wght@400;500;600&display=swap');
      body {{ margin:0; font-family:'Plus Jakarta Sans',sans-serif; background:transparent; }}
      .scene {{ perspective:1400px; width:100%; }}
      .card {{
        display:grid; grid-template-columns:1fr;
        transform-style:preserve-3d;
        transition: transform 0.55s cubic-bezier(0.34, 1.56, 0.64, 1);
        cursor:pointer;
      }}
      .card.flipped {{ transform: rotateY(180deg); }}
      .face {{
        grid-column:1; grid-row:1;
        backface-visibility:hidden; -webkit-backface-visibility:hidden;
        background:#FFFFFF; border:1.5px solid #FED7AA; border-radius:18px;
        padding:24px; min-height:290px; box-sizing:border-box;
        display:flex; flex-direction:column; justify-content:space-between;
        box-shadow: 0 2px 10px rgba(234,88,12,0.06);
      }}
      .front {{ transform: rotateY(0deg) translateZ(1px); }}
      .back {{ transform: rotateY(180deg) translateZ(1px); border-color:#FB923C; border-width:2px; }}
      .meta {{ font-size:12px; color:#78716C; }}
      .meta span {{ color:#EA580C; font-weight:700; }}
      .q-text {{ font-family:'Bricolage Grotesque',sans-serif; font-size:21px; font-weight:700; color:#1C1917; line-height:1.35; margin:16px 0; }}
      .hint-box {{ display:none; background:#FFFBEB; border:1px solid #FDE68A; padding:10px 12px; border-radius:10px; font-size:13px; color:#92400E; margin-top:8px; }}
      .btn-hint {{ background:#FFF7ED; border:none; padding:7px 12px; border-radius:10px; font-size:12px; font-weight:600; color:#C2410C; cursor:pointer; }}
      .formula-box {{ background:#FFFBF6; border:1px solid #FED7AA; border-radius:12px; padding:10px 14px; margin:10px 0; }}
      .formula-val {{ font-family:'IBM Plex Mono',monospace; font-size:13px; color:#C2410C; font-weight:600; }}
      .grid2 {{ display:grid; grid-template-columns:1fr 1fr; gap:10px; margin-top:8px; }}
      .mini {{ background:#FFF7ED; border-radius:10px; padding:10px; font-size:12px; color:#44403C; line-height:1.45; }}
      @media (max-width:600px) {{ .grid2 {{ grid-template-columns:1fr; }} }}
    </style>
    <div class="scene">
      <div id="fc" class="card" onclick="this.classList.toggle('flipped')">
        <div class="face front">
          <div class="meta"><span>{topic}</span> · Tingkat {diff}</div>
          <div>
            <div class="q-text">{q}</div>
            <div id="hintBox" class="hint-box" onclick="event.stopPropagation()"><b>Petunjuk:</b> {h}</div>
          </div>
          <div style="display:flex;justify-content:space-between;align-items:center;border-top:1px solid #FFEDD5;padding-top:12px;">
            <button class="btn-hint" onclick="event.stopPropagation(); const b=document.getElementById('hintBox'); b.style.display=(b.style.display==='block'?'none':'block');">💡 Intip Petunjuk</button>
            <span style="font-size:12px;color:#EA580C;font-weight:600;">Klik kartu untuk membalik ↻</span>
          </div>
        </div>
        <div class="face back">
          <div class="meta"><span style="color:#059669;">Pembahasan Analitik</span> · {topic}</div>
          <div style="font-size:14px;color:#1C1917;line-height:1.55;margin-top:8px;">{a}</div>
          <div class="formula-box">
            <div style="font-size:11px;color:#78716C;margin-bottom:3px;">Persamaan Kunci</div>
            <div class="formula-val">{f}</div>
          </div>
          <div class="grid2">
            <div class="mini"><b>Contoh Hitungan:</b><br>{ex}</div>
            <div class="mini"><b>Catatan Praktikum:</b><br>{tip}</div>
          </div>
        </div>
      </div>
    </div>
    """
    components.html(html_code, height=390)


# ==============================================================================
# HEADER & SIDEBAR PROGRES
# ==============================================================================
all_cards = st.session_state.custom_cards + DEFAULT_FLASHCARDS
mastered_count = sum(1 for c in all_cards if st.session_state.mastery.get(c["id"]) == "mastered")

with st.sidebar:
    st.markdown("### 🍊 Card & Calc")
    st.caption("Prodi Nanoteknologi Pangan · Kimia Analitik")
    st.progress(mastered_count / len(all_cards) if all_cards else 0.0)
    st.write(f"**{mastered_count} / {len(all_cards)}** kartu sudah dikuasai")
    st.divider()
    render_nanolabu_mascot()
    st.divider()
    if st.button("Reset Progres Belajar", use_container_width=True):
        st.session_state.mastery = {}
        st.rerun()

st.title("Card & Calc — Kimia Analitik Nanoteknologi Pangan")
st.caption("Media pembelajaran interaktif dengan flashcard 3D, kalkulator laboratorium, simulator titrasi, kuis, dan tabel referensi.")

tab_fc, tab_calc, tab_quiz, tab_ref = st.tabs(
    ["🃏 Flashcard Konsep", "🧮 Kalkulator & Simulator Lab", "📝 Kuis Analitik", "📚 Referensi Lab"]
)

# ==============================================================================
# TAB 1: FLASHCARD INTERAKTIF
# ==============================================================================
with tab_fc:
    col_f1, col_f2 = st.columns([2, 1])
    with col_f1:
        topic_choice = st.selectbox(
            "Filter Topik",
            options=["all"] + list(TOPIC_LABELS.keys()),
            format_func=lambda k: "Semua Topik" if k == "all" else TOPIC_LABELS[k],
        )
    with col_f2:
        search_q = st.text_input("Cari istilah / rumus", placeholder="Contoh: kurkumin, pKa, Uji-Q...")

    filtered_cards = [
        c for c in all_cards
        if (topic_choice == "all" or c["topic"] == topic_choice)
        and (
            not search_q.strip()
            or search_q.lower() in (c["question"] + c["answer"] + c["formula"]).lower()
        )
    ]

    if not filtered_cards:
        st.info("Tidak ada kartu yang cocok dengan filter saat ini.")
    else:
        st.session_state.card_idx = min(st.session_state.card_idx, len(filtered_cards) - 1)
        curr = filtered_cards[st.session_state.card_idx]
        status_now = st.session_state.mastery.get(curr["id"], "new")

        st.caption(f"Kartu {st.session_state.card_idx + 1} dari {len(filtered_cards)} · Status: **{status_now.upper()}**")
        render_flip_card(curr)

        c1, c2, c3, c4, c5 = st.columns(5)
        with c1:
            if st.button("⬅️ Sebelumnya", use_container_width=True):
                st.session_state.card_idx = (st.session_state.card_idx - 1) % len(filtered_cards)
                st.rerun()
        with c2:
            if st.button("➡️ Berikutnya", use_container_width=True):
                st.session_state.card_idx = (st.session_state.card_idx + 1) % len(filtered_cards)
                st.rerun()
        with c3:
            if st.button("🔀 Acak", use_container_width=True):
                st.session_state.card_idx = random.randint(0, len(filtered_cards) - 1)
                st.rerun()
        with c4:
            if st.button("🟠 Perlu Ulang", use_container_width=True):
                st.session_state.mastery[curr["id"]] = "learning"
                st.session_state.card_idx = (st.session_state.card_idx + 1) % len(filtered_cards)
                st.rerun()
        with c5:
            if st.button("✅ Sudah Paham", type="primary", use_container_width=True):
                st.session_state.mastery[curr["id"]] = "mastered"
                st.toast("Mantap! Kartu ditandai sudah paham.", icon="🎉")
                st.session_state.card_idx = (st.session_state.card_idx + 1) % len(filtered_cards)
                st.rerun()

    with st.expander("➕ Tambah Flashcard Pribadi"):
        with st.form("add_card_form", clear_on_submit=True):
            n_topic = st.selectbox("Topik", list(TOPIC_LABELS.keys()), format_func=lambda k: TOPIC_LABELS[k])
            n_diff = st.selectbox("Tingkat", ["Dasar", "Menengah", "Lanjut"])
            n_q = st.text_area("Pertanyaan")
            n_a = st.text_area("Jawaban Lengkap")
            n_f = st.text_input("Rumus Kunci", value="Sesuai prinsip kimia analitik")
            n_ex = st.text_input("Contoh Kasus (opsional)")
            if st.form_submit_button("Simpan Kartu", type="primary"):
                if n_q.strip() and n_a.strip():
                    st.session_state.custom_cards.insert(0, {
                        "id": f"custom-{int(datetime.now().timestamp())}",
                        "topic": n_topic,
                        "topicLabel": TOPIC_LABELS[n_topic],
                        "difficulty": n_diff,
                        "question": n_q.strip(),
                        "hint": "Identifikasi spesi dan kesetimbangannya.",
                        "answer": n_a.strip(),
                        "formula": n_f.strip(),
                        "example": n_ex.strip() or "-",
                        "labTip": "Catatan pribadi mahasiswa.",
                    })
                    st.success("Kartu baru ditambahkan!")
                    st.rerun()


# ==============================================================================
# TAB 2: KALKULATOR & SIMULATOR LABORATORIUM
# ==============================================================================
with tab_calc:
    calc_mode = st.radio(
        "Pilih Modul Kalkulator",
        [
            "Molaritas & Pengenceran",
            "pH & Larutan Buffer",
            "Simulator Kurva Titrasi",
            "Spektrofotometri UV-Vis",
            "Gravimetri & Uji-Q Dixon",
        ],
        horizontal=True,
    )

    if calc_mode == "Molaritas & Pengenceran":
        sub = st.radio(
            "Mode Perhitungan",
            ["Molaritas & N", "Pengenceran M₁V₁=M₂V₂"],
            horizontal=True,
            key="sub_molaritas",
        )
        if sub == "Molaritas & N":
            col_l, col_r = st.columns([1, 1.3])
            with col_l:
                mass = st.number_input("Massa Zat (gram)", min_value=0.0, value=2.0, step=0.1)
                mr = st.number_input("Massa Molar Mr (g/mol)", min_value=0.1, value=40.0, step=0.5)
                vol_ml = st.number_input("Volume Larutan (mL)", min_value=1.0, value=250.0, step=10.0)
                val = st.number_input("Faktor Ekivalen (n)", min_value=1, max_value=10, value=1)
            with col_r:
                vol_l = vol_ml / 1000.0
                mol = mass / mr
                molar = mol / vol_l
                norm = molar * val
                ppm = (mass * 1000.0) / vol_l
                m1_c, m2_c, m3_c = st.columns(3)
                m1_c.metric("Molaritas (M)", f"{molar:.4f}")
                m2_c.metric("Normalitas (N)", f"{norm:.4f}")
                m3_c.metric("Kadar (ppm)", f"{ppm:.1f}")
                st.code(f"1. n = {mass} / {mr} = {mol:.5f} mol\n2. M = {mol:.5f} / {vol_l:.3f} L = {molar:.4f} M\n3. N = {molar:.4f} × {val} = {norm:.4f} N")
        else:
            col_l, col_r = st.columns([1, 1.3])
            with col_l:
                m1_val = st.number_input("Konsentrasi Stok M₁ (M)", min_value=0.01, value=2.0, step=0.1)
                m2_val = st.number_input("Konsentrasi Target M₂ (M)", min_value=0.001, value=0.2, step=0.05)
                v2_val = st.number_input("Volume Akhir V₂ (mL)", min_value=1.0, value=250.0, step=10.0)
            with col_r:
                v1_val = (m2_val * v2_val) / m1_val
                pelarut = max(0.0, v2_val - v1_val)
                k1, k2 = st.columns(2)
                k1.metric("Volume Stok Dipipet (V₁)", f"{v1_val:.2f} mL")
                k2.metric("Akuades Ditambahkan", f"{pelarut:.2f} mL")
                if v1_val > v2_val:
                    st.warning("M₂ lebih besar dari stok M₁. Pengenceran tidak dapat menaikkan konsentrasi.")

    elif calc_mode == "pH & Larutan Buffer":
        col_l, col_r = st.columns([1, 1.3])
        with col_l:
            sys_ph = st.selectbox("Jenis Larutan", ["Asam Kuat", "Basa Kuat", "Asam Lemah", "Basa Lemah", "Buffer Asam (HA + A⁻)"])
            c_a = st.number_input("Konsentrasi Utama (M)", min_value=1e-5, value=0.10, format="%.4f")
            pka_v = 4.76
            c_conj = 0.10
            if sys_ph in ["Asam Lemah", "Basa Lemah", "Buffer Asam (HA + A⁻)"]:
                pka_v = st.number_input("Nilai pKa / pKb", min_value=0.5, max_value=13.5, value=4.76, step=0.05)
            if sys_ph == "Buffer Asam (HA + A⁻)":
                c_conj = st.number_input("Konsentrasi Basa Konjugasi [A⁻] (M)", min_value=0.001, value=0.10, step=0.01)

        with col_r:
            kw = 1e-14
            if sys_ph == "Asam Kuat":
                h_plus = (c_a + math.sqrt(c_a**2 + 4 * kw)) / 2
                ph_res = -math.log10(h_plus)
            elif sys_ph == "Basa Kuat":
                oh_min = (c_a + math.sqrt(c_a**2 + 4 * kw)) / 2
                ph_res = 14.0 + math.log10(oh_min)
            elif sys_ph == "Asam Lemah":
                ka = 10 ** (-pka_v)
                h_plus = (-ka + math.sqrt(ka**2 + 4 * ka * c_a)) / 2
                ph_res = -math.log10(max(h_plus, 1e-7))
            elif sys_ph == "Basa Lemah":
                kb = 10 ** (-pka_v)
                oh_min = (-kb + math.sqrt(kb**2 + 4 * kb * c_a)) / 2
                ph_res = 14.0 + math.log10(max(oh_min, 1e-7))
            else:
                ph_res = pka_v + math.log10(c_conj / c_a)

            ph_res = max(0.0, min(14.0, ph_res))
            p1, p2, p3 = st.columns(3)
            p1.metric("pH", f"{ph_res:.2f}")
            p2.metric("pOH", f"{14 - ph_res:.2f}")
            sifat = "Asam" if ph_res < 6.8 else ("Basa" if ph_res > 7.2 else "Netral")
            p3.metric("Sifat", sifat)

            # Visual spektrum pH dengan Plotly
            fig_ph = go.Figure(go.Indicator(
                mode="gauge+number",
                value=ph_res,
                title={"text": "Skala pH (0–14)"},
                gauge={
                    "axis": {"range": [0, 14]},
                    "bar": {"color": "#1C1917"},
                    "steps": [
                        {"range": [0, 4], "color": "#FCA5A5"},
                        {"range": [4, 6.5], "color": "#FDBA74"},
                        {"range": [6.5, 7.5], "color": "#6EE7B7"},
                        {"range": [7.5, 10.5], "color": "#7DD3FC"},
                        {"range": [10.5, 14], "color": "#A5B4FC"},
                    ],
                },
            ))
            fig_ph.update_layout(height=250, margin=dict(t=40, b=10, l=20, r=20), paper_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig_ph, use_container_width=True)

    elif calc_mode == "Simulator Kurva Titrasi":
        col_l, col_r = st.columns([1, 1.5])
        with col_l:
            t_mode = st.selectbox("Sistem Titrasi", ["Asam Lemah + Basa Kuat", "Asam Kuat + Basa Kuat", "Basa Lemah + Asam Kuat"])
            t_ca = st.number_input("Kons. Analit (M)", min_value=0.01, max_value=2.0, value=0.10, step=0.01)
            t_va = st.number_input("Vol. Analit (mL)", min_value=5.0, max_value=100.0, value=25.0, step=5.0)
            t_cb = st.number_input("Kons. Titran (M)", min_value=0.01, max_value=2.0, value=0.10, step=0.01)
            t_pka = 4.76
            if t_mode != "Asam Kuat + Basa Kuat":
                t_pka = st.number_input("pKa / pKb Analit", min_value=1.0, max_value=11.0, value=4.76, step=0.1)

            v_eq = (t_ca * t_va) / t_cb
            max_vb = max(10.0, math.ceil((v_eq * 2) / 5.0) * 5.0)
            v_b = st.slider("Volume Titran Ditambahkan (mL)", 0.0, float(max_vb), min(float(v_eq / 2), float(max_vb)), step=0.2)
            ind_names = [d["Indikator"] for d in INDICATOR_DATA]
            ind_choice = st.selectbox("Indikator", ind_names, index=3)
            ind_obj = next(d for d in INDICATOR_DATA if d["Indikator"] == ind_choice)

        with col_r:
            vols = sorted(set(list(np.linspace(0, max_vb, 90)) + list(np.linspace(max(0, v_eq - 2), min(max_vb, v_eq + 2), 40))))
            phs = [calc_titration_ph(t_mode, t_ca, t_va, t_cb, v, t_pka) for v in vols]
            cur_ph = calc_titration_ph(t_mode, t_ca, t_va, t_cb, v_b, t_pka)
            eq_ph = calc_titration_ph(t_mode, t_ca, t_va, t_cb, v_eq, t_pka)

            c1, c2, c3 = st.columns(3)
            c1.metric("pH Saat Ini", f"{cur_ph:.2f}")
            c2.metric("Volume Ekivalen", f"{v_eq:.2f} mL")
            c3.metric("pH Ekivalen", f"{eq_ph:.2f}")

            fig = go.Figure()
            fig.add_hrect(
                y0=ind_obj["low"], y1=ind_obj["high"],
                fillcolor=ind_obj["base_hex"], opacity=0.18, line_width=0,
                annotation_text=f"Zona {ind_obj['Indikator']} ({ind_obj['low']}–{ind_obj['high']})",
            )
            fig.add_trace(go.Scatter(x=vols, y=phs, mode="lines", name="Kurva pH", line=dict(color="#EA580C", width=3)))
            fig.add_trace(go.Scatter(x=[v_eq], y=[eq_ph], mode="markers", name="Titik Ekivalen", marker=dict(color="#059669", size=10)))
            fig.add_trace(go.Scatter(x=[v_b], y=[cur_ph], mode="markers", name="Posisi Buret", marker=dict(color="#1C1917", size=12, line=dict(color="#FFFFFF", width=2))))
            fig.update_layout(
                xaxis_title="Volume Titran (mL)", yaxis_title="pH", yaxis_range=[0, 14],
                height=350, margin=dict(t=20, b=30, l=40, r=20), paper_bgcolor="rgba(0,0,0,0)",
            )
            st.plotly_chart(fig, use_container_width=True)

    elif calc_mode == "Spektrofotometri UV-Vis":
        col_l, col_r = st.columns([1, 1.4])
        with col_l:
            preset_pigmen = st.selectbox("Preset Pigmen Pangan", ["Custom", "Kurkumin (λ 425 nm)", "β-Karoten (λ 450 nm)"])
            def_eps = 55000.0 if "Kurkumin" in preset_pigmen else (139000.0 if "Karoten" in preset_pigmen else 12000.0)
            eps = st.number_input("Absorptivitas Molar ε (L/mol·cm)", min_value=1.0, value=def_eps, step=500.0)
            b_cm = st.number_input("Tebal Kuvet b (cm)", min_value=0.1, value=1.0, step=0.1)
            c_mol = st.number_input("Konsentrasi c (mol/L)", min_value=1e-7, value=1e-5, format="%.7f")
        with col_r:
            abs_val = eps * b_cm * c_mol
            pct_t = (10 ** (-abs_val)) * 100.0
            s1, s2 = st.columns(2)
            s1.metric("Absorbansi (A)", f"{abs_val:.4f}")
            s2.metric("Transmitansi (%T)", f"{pct_t:.2f}%")
            if 0.2 <= abs_val <= 0.8:
                st.success("● Berada dalam rentang optimal Hukum Lambert-Beer (0,20 ≤ A ≤ 0,80).")
            elif abs_val < 0.2:
                st.warning("▲ Absorbansi rendah (< 0,20): rentan derau fotometrik.")
            else:
                st.warning("▲ Absorbansi tinggi (> 0,80): pertimbangkan pengenceran sampel.")

            c_grid = np.linspace(0, max(c_mol * 1.6, 1e-5), 50)
            a_grid = eps * b_cm * c_grid
            fig_uv = go.Figure()
            fig_uv.add_hrect(y0=0.2, y1=0.8, fillcolor="#10B981", opacity=0.14, line_width=0, annotation_text="Rentang Optimal")
            fig_uv.add_trace(go.Scatter(x=c_grid, y=a_grid, mode="lines", name="Kurva Kalibrasi", line=dict(color="#EA580C", width=3)))
            fig_uv.add_trace(go.Scatter(x=[c_mol], y=[abs_val], mode="markers", name="Sampel", marker=dict(color="#1C1917", size=11)))
            fig_uv.update_layout(xaxis_title="Konsentrasi (mol/L)", yaxis_title="Absorbansi (A)", height=290, margin=dict(t=20, b=30), paper_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig_uv, use_container_width=True)

    else:
        sub_g = st.radio(
            "Pilih Analisis",
            ["Faktor Gravimetri", "Statistika & Uji-Q Dixon"],
            horizontal=True,
            key="sub_gravimetri",
        )
        if sub_g == "Faktor Gravimetri":
            g1, g2 = st.columns(2)
            with g1:
                m_sampel = st.number_input("Massa Sampel (g)", min_value=0.001, value=0.85, step=0.01)
                m_endap = st.number_input("Massa Endapan (g)", min_value=0.0, value=0.425, step=0.01)
                stoich_a = st.number_input("Koefisien Analit (a)", min_value=1, max_value=10, value=1)
            with g2:
                mr_a = st.number_input("Mr Analit (g/mol)", min_value=1.0, value=35.45)
                mr_p = st.number_input("Mr Endapan (g/mol)", min_value=1.0, value=143.32)
                stoich_b = st.number_input("Koefisien Endapan (b)", min_value=1, max_value=10, value=1)
            fg = (stoich_a * mr_a) / (stoich_b * mr_p)
            kadar = ((m_endap * fg) / m_sampel) * 100.0
            r1, r2, r3 = st.columns(3)
            r1.metric("Faktor Gravimetri", f"{fg:.4f}")
            r2.metric("Massa Analit", f"{m_endap * fg:.4f} g")
            r3.metric("% Kadar Analit", f"{kadar:.2f}%")
        else:
            raw_txt = st.text_area("Masukkan Data Replikasi (pisahkan koma/spasi)", value="24.12, 24.15, 24.10, 24.14, 24.58")
            nums = []
            for token in raw_txt.replace(",", " ").split():
                try:
                    nums.append(float(token))
                except ValueError:
                    pass
            if len(nums) >= 3:
                arr = np.sort(np.array(nums))
                mean_v = float(np.mean(arr))
                sd_v = float(np.std(arr, ddof=1))
                rsd_v = (sd_v / abs(mean_v)) * 100.0 if mean_v != 0 else 0.0
                rng = arr[-1] - arr[0]
                gap_low = arr[1] - arr[0]
                gap_high = arr[-1] - arr[-2]
                suspect = arr[-1] if gap_high >= gap_low else arr[0]
                q_calc = (max(gap_high, gap_low) / rng) if rng > 0 else 0.0
                q_crit = DIXON_Q_95.get(min(10, max(3, len(arr))), 0.466)

                s1, s2, s3 = st.columns(3)
                s1.metric("Rata-rata (x̄)", f"{mean_v:.3f}")
                s2.metric("Std. Deviasi (s)", f"{sd_v:.4f}")
                s3.metric("%RSD", f"{rsd_v:.2f}%")
                if q_calc > q_crit:
                    st.error(f"▲ Nilai {suspect} adalah PENCILAN (Q_hitung = {q_calc:.3f} > Q_kritis = {q_crit:.3f}) — disarankan ditolak.")
                else:
                    st.success(f"● Tidak ada pencilan signifikan (Q_hitung = {q_calc:.3f} ≤ Q_kritis = {q_crit:.3f}).")
            else:
                st.info("Masukkan minimal 3 angka untuk menjalankan Uji-Q Dixon.")


# ==============================================================================
# TAB 3: KUIS ANALITIK
# ==============================================================================
with tab_quiz:
    q_idx = st.session_state.quiz_idx
    if q_idx >= len(QUIZ_QUESTIONS):
        pct = round((st.session_state.quiz_score / len(QUIZ_QUESTIONS)) * 100)
        st.success(f"🎉 Evaluasi Selesai! Skor Akhir Anda: **{pct}%** ({st.session_state.quiz_score}/{len(QUIZ_QUESTIONS)} benar)")
        if st.button("Ulangi Kuis", type="primary"):
            st.session_state.quiz_idx = 0
            st.session_state.quiz_score = 0
            st.session_state.quiz_answered = None
            st.rerun()
    else:
        q_item = QUIZ_QUESTIONS[q_idx]
        st.caption(f"{q_item['topicLabel']} · Soal {q_idx + 1} dari {len(QUIZ_QUESTIONS)} · Skor sementara: {st.session_state.quiz_score}")
        st.subheader(q_item["question"])

        picked = st.radio("Pilih jawaban:", q_item["options"], index=None, key=f"radio_{q_item['id']}")
        if st.button("Periksa Jawaban", type="primary", disabled=(picked is None or st.session_state.quiz_answered is not None)):
            ans_idx = q_item["options"].index(picked)
            st.session_state.quiz_answered = ans_idx
            if ans_idx == q_item["correctIndex"]:
                st.session_state.quiz_score += 1
            st.rerun()

        if st.session_state.quiz_answered is not None:
            if st.session_state.quiz_answered == q_item["correctIndex"]:
                st.success(f"● Jawaban Benar! Rumus: `{q_item['formula']}`\n\n{q_item['explanation']}")
            else:
                st.error(f"▲ Belum tepat. Jawaban benar: **{q_item['options'][q_item['correctIndex']]}**\n\nRumus: `{q_item['formula']}`\n\n{q_item['explanation']}")
            if st.button("Soal Berikutnya ➡️"):
                st.session_state.quiz_idx += 1
                st.session_state.quiz_answered = None
                st.rerun()


# ==============================================================================
# TAB 4: TABEL REFERENSI LAB
# ==============================================================================
with tab_ref:
    st.subheader("Daftar Pereaksi & Standar Primer Laboratorium")
    st.dataframe(pd.DataFrame(REAGENT_DATA), use_container_width=True, hide_index=True)

    st.subheader("Tabel Trayek pH Indikator Asam-Basa")
    st.dataframe(
        pd.DataFrame(INDICATOR_DATA)[["Indikator", "Trayek pH", "Warna Asam", "Warna Basa"]],
        use_container_width=True,
        hide_index=True,
    )